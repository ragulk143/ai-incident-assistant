# ImagePullBackOff

## Symptom
Kubernetes cannot pull the configured container image.

## Checks
1. Run kubectl describe pod.
2. Inspect image name and tag.
3. Check registry availability.
4. Verify image pull secret configuration and permissions.

## Fix
1. Correct the image name or tag.
2. Configure valid registry credentials.
3. Verify registry access.
4. Redeploy the workload.

restart_helps: no
