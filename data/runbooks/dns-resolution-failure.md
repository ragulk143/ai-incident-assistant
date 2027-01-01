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
