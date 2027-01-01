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
