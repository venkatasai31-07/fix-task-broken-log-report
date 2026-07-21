A critical storage array server host encountered an unexpected outage. The storage subsystem consists of a degraded RAID array (`/dev/md0`) underlying an LVM2 Volume Group (`vg_secure`) and Logical Volume (`lv_data`) formatted with Ext4, mounting at `/mnt/secure_data`.

Perform disaster recovery on the storage subsystem to restore access to the data volume and document the environment state.

Your objective is to:
1. Inspect the block devices and force reassembly of the degraded software RAID array (`/dev/md0`).
2. Restore the corrupted LVM2 Volume Group (`vg_secure`) metadata using the correct backup configuration file under `/etc/lvm/backup/` that matches the current Physical Volume UUIDs.
3. Repair any filesystem corruption on `/dev/vg_secure/lv_data` and ensure the filesystem mounts reliably at `/mnt/secure_data`.
4. Update `/etc/fstab` with the persistent UUID of `/dev/vg_secure/lv_data` so that it mounts cleanly at `/mnt/secure_data`.
5. Generate a JSON verification report at `/app/storage_report.json`.

The report at `/app/storage_report.json` must strictly adhere to the following structure:
- `mount_point`: The exact mount path (`"/mnt/secure_data"`).
- `vg_name`: The Volume Group name (`"vg_secure"`).
- `lv_capacity_bytes`: The total capacity of `/dev/vg_secure/lv_data` in bytes as an integer (retrieved via `blockdev --getsize64 /dev/vg_secure/lv_data`).
- `fs_uuid`: The UUID of the Ext4 filesystem on `/dev/vg_secure/lv_data` (string).
- `pv_uuid`: The UUID of the Physical Volume backing `vg_secure` (string).
- `data_file_sha256`: The SHA-256 hash of `/mnt/secure_data/audit.log` (string).

Success Criteria:
1. `/dev/md0` and `/dev/vg_secure/lv_data` are active, and `/mnt/secure_data` is mounted and writable.
2. `/etc/fstab` contains a valid persistent `UUID=` entry for `/mnt/secure_data`.
3. The file `/mnt/secure_data/audit.log` is accessible and its SHA-256 hash matches the original data.
4. `/app/storage_report.json` exists, is valid JSON, and contains accurate live system values matching kernel state.
