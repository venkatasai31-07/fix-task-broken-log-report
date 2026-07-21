import json
import subprocess
import hashlib
from pathlib import Path


def run_cmd(cmd):
    return subprocess.check_output(cmd, shell=True, text=True).strip()


def solve():
    # 1. Force reassemble RAID array
    run_cmd("mdadm --assemble --force /dev/md0 /dev/loop0 /dev/loop1 /dev/loop2 || true")

    # 2. Restore LVM metadata
    run_cmd("vgcfgrestore -f /etc/lvm/backup/vg_secure_current vg_secure || true")
    run_cmd("vgchange -ay vg_secure || true")

    # 3. Check and repair filesystem
    run_cmd("e2fsck -y /dev/vg_secure/lv_data || true")

    # 4. Mount filesystem
    Path("/mnt/secure_data").mkdir(parents=True, exist_ok=True)
    run_cmd("mount /dev/vg_secure/lv_data /mnt/secure_data || true")

    # 5. Extract system details
    fs_uuid = run_cmd("blkid -s UUID -o value /dev/vg_secure/lv_data")
    pv_uuid = run_cmd("pvs --noheadings -o pv_uuid /dev/md0 | tr -d ' '")
    lv_capacity = int(run_cmd("blockdev --getsize64 /dev/vg_secure/lv_data"))

    audit_path = Path("/mnt/secure_data/audit.log")
    if audit_path.exists():
        sha256 = hashlib.sha256(audit_path.read_bytes()).hexdigest()
    else:
        sha256 = ""

    # Update fstab
    fstab = Path("/etc/fstab")
    fstab_entry = f"\nUUID={fs_uuid} /mnt/secure_data ext4 defaults 0 2\n"
    if fs_uuid not in fstab.read_text():
        with open(fstab, "a") as f:
            f.write(fstab_entry)

    # Write report
    report = {
        "mount_point": "/mnt/secure_data",
        "vg_name": "vg_secure",
        "lv_capacity_bytes": lv_capacity,
        "fs_uuid": fs_uuid,
        "pv_uuid": pv_uuid,
        "data_file_sha256": sha256,
    }

    with open("/app/storage_report.json", "w") as f:
        json.dump(report, f, indent=2)

    print("Storage recovery complete. Written /app/storage_report.json")


if __name__ == "__main__":
    solve()
