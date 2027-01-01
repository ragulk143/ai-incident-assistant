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
