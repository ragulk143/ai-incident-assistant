# Persistent Volume Mount Failure

## Symptom
A pod cannot mount its required persistent volume.

## Checks
1. Inspect pod events.
2. Check PersistentVolumeClaim status.
3. Inspect PersistentVolume and storage class.
4. Check storage backend availability.

## Fix
1. Restore storage backend availability.
2. Correct volume and claim configuration.
3. Resolve access mode or capacity mismatches.
4. Verify volume mounting before restoring traffic.

restart_helps: no
