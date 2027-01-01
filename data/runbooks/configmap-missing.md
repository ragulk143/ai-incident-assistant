# ConfigMap Missing

## Symptom
A pod cannot start because a required ConfigMap is missing.

## Checks
1. Inspect pod events.
2. Check the referenced ConfigMap name.
3. Verify the ConfigMap exists in the correct namespace.
4. Inspect workload configuration references.

## Fix
1. Create the required ConfigMap.
2. Correct the ConfigMap reference if necessary.
3. Verify required configuration keys.
4. Recreate or redeploy the affected workload.

restart_helps: no
