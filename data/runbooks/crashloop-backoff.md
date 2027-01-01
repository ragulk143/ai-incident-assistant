# CrashLoopBackOff

## Symptom
A Kubernetes container repeatedly starts and crashes.

## Checks
1. Run kubectl describe pod.
2. Inspect container restart count and events.
3. Check current and previous container logs.
4. Inspect startup configuration and environment variables.

## Fix
1. Identify the application startup error.
2. Correct invalid configuration or application defects.
3. Verify required dependencies are available.
4. Deploy the corrected application.

restart_helps: no
