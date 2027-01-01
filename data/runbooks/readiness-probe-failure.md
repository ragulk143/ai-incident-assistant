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
