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
