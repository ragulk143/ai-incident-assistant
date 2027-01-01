# Disk Pressure

## Symptom
A Kubernetes node reports DiskPressure or workloads fail because storage is full.

## Checks
1. Inspect node conditions.
2. Check available filesystem space.
3. Inspect container logs and temporary files.
4. Check ephemeral storage usage.

## Fix
1. Remove unnecessary temporary files safely.
2. Configure log rotation.
3. Increase storage capacity when justified.
4. Monitor filesystem usage.

restart_helps: no
