# OOMKilled Container

## Symptom
A Kubernetes container repeatedly terminates with the OOMKilled reason.

## Checks
1. Run kubectl describe pod.
2. Check the container's last termination reason.
3. Inspect memory usage and configured memory limits.
4. Review application logs for memory spikes.

## Fix
1. Identify memory-intensive application operations.
2. Fix memory leaks or excessive memory allocation.
3. Increase the container memory limit if justified.
4. Monitor memory consumption after deployment.

restart_helps: no
