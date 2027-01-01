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
