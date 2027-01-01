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
