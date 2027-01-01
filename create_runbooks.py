from pathlib import Path

RUNBOOKS = {
    "crashloop-backoff.md": """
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
""",
    "imagepullbackoff.md": """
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
""",
    "readiness-probe-failure.md": """
# Readiness Probe Failure

## Symptom
A pod is running but is not marked Ready.

## Checks
1. Inspect pod events.
2. Check readiness probe path and port.
3. Inspect application health endpoint.
4. Check application startup time.

## Fix
1. Correct the readiness endpoint or port.
2. Ensure the endpoint reports healthy status correctly.
3. Adjust probe timing when justified.
4. Deploy the corrected configuration.

restart_helps: no
""",
    "liveness-probe-failure.md": """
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
""",
    "bad-api-key.md": """
# Bad API Key

## Symptom
Requests to an external API fail with an authentication error.

## Checks
1. Inspect application logs for authentication status codes.
2. Check whether the API key environment variable exists.
3. Verify the key with the service provider.
4. Check whether the key was revoked or rotated.

## Fix
1. Obtain a valid API key.
2. Update the secret securely.
3. Restart or redeploy the application to load the new secret.
4. Verify authentication with a safe test request.

restart_helps: no
""",
    "api-rate-limit.md": """
# API Rate Limit

## Symptom
An external API returns HTTP 429 Too Many Requests.

## Checks
1. Inspect application logs for HTTP 429 responses.
2. Check provider rate-limit headers.
3. Review request volume and retry behavior.
4. Check whether multiple workers share the same quota.

## Fix
1. Respect the provider's Retry-After header.
2. Add exponential backoff.
3. Reduce unnecessary requests.
4. Request a higher quota if appropriate.

restart_helps: no
""",
    "corrupted-index.md": """
# Corrupted Vector Index

## Symptom
The RAG application cannot load or search its FAISS index.

## Checks
1. Inspect application logs for index loading errors.
2. Check whether the index file exists.
3. Check file size and read permissions.
4. Verify the index dimension matches the embedding model.

## Fix
1. Preserve the corrupted index for investigation.
2. Rebuild the index from the original runbook documents.
3. Verify vector dimensions and index loading.
4. Run retrieval tests before restoring service.

restart_helps: no
""",
    "database-connection-failure.md": """
# Database Connection Failure

## Symptom
The application cannot establish a database connection.

## Checks
1. Inspect application logs for connection errors.
2. Verify database hostname and port.
3. Check database health and network connectivity.
4. Verify credentials and connection limits.

## Fix
1. Restore database availability.
2. Correct connection configuration.
3. Update invalid credentials securely.
4. Verify connectivity with a safe health check.

restart_helps: no
""",
    "high-cpu-usage.md": """
# High CPU Usage

## Symptom
An application container continuously consumes excessive CPU.

## Checks
1. Inspect CPU usage metrics.
2. Check container CPU limits and requests.
3. Review application logs.
4. Identify expensive requests or background jobs.

## Fix
1. Identify and optimize CPU-intensive operations.
2. Reduce unnecessary background work.
3. Scale resources when justified.
4. Monitor CPU usage after deployment.

restart_helps: no
""",
    "pod-pending.md": """
# Pod Pending

## Symptom
A Kubernetes pod remains in Pending state.

## Checks
1. Run kubectl describe pod.
2. Inspect scheduling events.
3. Check node resource availability.
4. Check persistent volume and node selector requirements.

## Fix
1. Resolve insufficient cluster resources.
2. Correct node selectors or affinity rules.
3. Resolve storage binding problems.
4. Allow the scheduler to place the pod.

restart_helps: no
""",
    "service-unavailable.md": """
# Service Unavailable

## Symptom
An application endpoint returns HTTP 503 Service Unavailable.

## Checks
1. Inspect service endpoints.
2. Check whether pods are Ready.
3. Inspect ingress or gateway logs.
4. Check application health and upstream dependencies.

## Fix
1. Restore healthy application pods.
2. Correct service selectors if necessary.
3. Restore unavailable upstream dependencies.
4. Verify endpoint availability.

restart_helps: no
""",
    "dns-resolution-failure.md": """
# DNS Resolution Failure

## Symptom
An application cannot resolve a required hostname.

## Checks
1. Inspect application DNS error logs.
2. Check the configured hostname.
3. Test DNS resolution from the affected environment.
4. Inspect cluster DNS service health.

## Fix
1. Correct invalid hostnames.
2. Restore cluster DNS availability.
3. Correct DNS configuration.
4. Verify name resolution.

restart_helps: no
""",
    "disk-pressure.md": """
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
""",
    "memory-leak.md": """
# Memory Leak

## Symptom
Application memory usage increases continuously over time.

## Checks
1. Inspect container memory metrics.
2. Review memory usage over time.
3. Check application logs.
4. Profile memory-intensive application operations.

## Fix
1. Identify and fix the memory leak.
2. Release unused resources.
3. Add appropriate memory limits.
4. Monitor memory after deployment.

restart_helps: no
""",
    "tls-certificate-expired.md": """
# TLS Certificate Expired

## Symptom
HTTPS requests fail because a TLS certificate has expired.

## Checks
1. Inspect the certificate validity period.
2. Check ingress or gateway TLS configuration.
3. Verify the certificate secret.
4. Inspect TLS handshake errors.

## Fix
1. Obtain or renew the certificate.
2. Update the Kubernetes TLS secret securely.
3. Verify certificate chain and hostname.
4. Test HTTPS connectivity.

restart_helps: no
""",
    "configmap-missing.md": """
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
""",
    "persistent-volume-mount-failure.md": """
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
""",
    "deployment-rollout-failure.md": """
# Deployment Rollout Failure

## Symptom
A Kubernetes deployment does not complete its rollout.

## Checks
1. Run kubectl rollout status deployment.
2. Inspect deployment and replica set events.
3. Check pod readiness and image status.
4. Review application logs.

## Fix
1. Identify the failing rollout condition.
2. Correct the image or deployment configuration.
3. Restore required replicas and dependencies.
4. Retry the rollout after validating the correction.

restart_helps: no
""",
    "network-policy-blocking.md": """
# Network Policy Blocking

## Symptom
Application pods cannot communicate with a required service.

## Checks
1. Inspect Kubernetes NetworkPolicy resources.
2. Verify source and destination namespaces.
3. Check ingress and egress rules.
4. Inspect application connection errors.

## Fix
1. Identify the required communication path.
2. Correct the relevant network policy rules.
3. Apply the corrected policy.
4. Verify connectivity without exposing unnecessary access.

restart_helps: no
""",
}

directory = Path("data/runbooks")
directory.mkdir(parents=True, exist_ok=True)

for filename, content in RUNBOOKS.items():
    (directory / filename).write_text(content.strip() + "\n", encoding="utf-8")

print(f"Created {len(RUNBOOKS)} runbooks.")
print(f"Total runbooks: {len(list(directory.glob('*.md')))}")
