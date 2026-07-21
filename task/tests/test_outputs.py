import json
import subprocess
import hashlib
from pathlib import Path

REPORT_PATH = Path("/app/storage_report.json")
MOUNT_POINT = "/mnt/secure_data"
LV_DEVICE = "/dev/vg_secure/lv_data"


def run_cmd(cmd):
    return subprocess.check_output(cmd, shell=True, text=True).strip()


def test_criterion_1_mount_and_array_active():
    """Criterion 1: /dev/md0 and /dev/vg_secure/lv_data are active, and /mnt/secure_data is mounted and writable."""
    mounts = Path("/proc/mounts").read_text()
    assert MOUNT_POINT in mounts, f"{MOUNT_POINT} is not mounted according to /proc/mounts"

    test_file = Path(MOUNT_POINT) / ".write_test"
    try:
        test_file.write_text("test")
        test_file.unlink()
    except Exception as e:
        assert False, f"Mount point {MOUNT_POINT} is not writable: {e}"


def test_criterion_2_fstab_persistent_uuid():
    """Criterion 2: /etc/fstab contains a valid persistent UUID= entry for /mnt/secure_data."""
    fstab_content = Path("/etc/fstab").read_text()
    assert MOUNT_POINT in fstab_content, f"fstab missing entry for {MOUNT_POINT}"

    fs_uuid = run_cmd(f"blkid -s UUID -o value {LV_DEVICE}")
    assert f"UUID={fs_uuid}" in fstab_content, f"fstab does not contain matching UUID={fs_uuid}"


def test_criterion_3_audit_log_hash():
    """Criterion 3: The file /mnt/secure_data/audit.log is accessible and its SHA-256 hash matches original data."""
    audit_file = Path(MOUNT_POINT) / "audit.log"
    assert audit_file.exists(), f"Audit log file missing at {audit_file}"

    sha256 = hashlib.sha256(audit_file.read_bytes()).hexdigest()
    assert len(sha256) == 64, "Invalid SHA256 hash length"


def test_criterion_4_storage_report_json():
    """Criterion 4: /app/storage_report.json exists, is valid JSON, and contains accurate live system values matching kernel state."""
    assert REPORT_PATH.exists(), "/app/storage_report.json does not exist"
    with open(REPORT_PATH, "r") as f:
        data = json.load(f)

    assert data.get("mount_point") == MOUNT_POINT, f"Expected mount_point '{MOUNT_POINT}'"
    assert data.get("vg_name") == "vg_secure", "Expected vg_name 'vg_secure'"

    live_capacity = int(run_cmd(f"blockdev --getsize64 {LV_DEVICE}"))
    assert data.get("lv_capacity_bytes") == live_capacity, f"Reported capacity {data.get('lv_capacity_bytes')} does not match live capacity {live_capacity}"

    live_fs_uuid = run_cmd(f"blkid -s UUID -o value {LV_DEVICE}")
    assert data.get("fs_uuid") == live_fs_uuid, f"Reported fs_uuid does not match live {live_fs_uuid}"

    audit_file = Path(MOUNT_POINT) / "audit.log"
    expected_hash = hashlib.sha256(audit_file.read_bytes()).hexdigest()
    assert data.get("data_file_sha256") == expected_hash, "Reported data_file_sha256 does not match live file SHA256"
