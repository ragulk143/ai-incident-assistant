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
