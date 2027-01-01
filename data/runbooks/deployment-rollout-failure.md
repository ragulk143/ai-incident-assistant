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
