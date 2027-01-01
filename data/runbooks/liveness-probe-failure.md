# Liveness Probe Failure

## Symptom
Kubernetes repeatedly restarts a container after liveness probe failures.

## Checks
1. Inspect pod events.
2. Check liveness probe path and port.
3. Review application logs.
4. Check whether the probe timeout is appropriate.

## Fix
1. Correct the health endpoint.
2. Fix application deadlocks or startup problems.
3. Adjust probe thresholds and timing when justified.
4. Redeploy the workload.

restart_helps: no
