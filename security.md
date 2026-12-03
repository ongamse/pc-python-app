# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

login() and create_user() now pass request values through query_db's args tuple with ? placeholders. Never format user data into a SQL string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-unpickle -->
### sec-no-unpickle — Never deserialize request data with pickle

The deserialization endpoint now parses base64-decoded JSON instead of calling pickle.loads. Use JSON for untrusted structured input.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shell commands

grep_processes runs ps with an argv list and shell=False and filters in Python. Never concatenate request values into a shell string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-controlled file paths

log_entry resolves the target path and rejects anything outside the per-user data directory. Apply the same resolve-and-confine check to any new user-supplied filename.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Allowlist redirect targets

Redirects built from request data go through _safe_redirect_target in auth.py, which allows only same-site relative paths and falls back to /. Reuse it for new redirects.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secrets-env -->
### sec-secrets-env — Load secrets from the environment

The Flask secret key now comes from FLASK_SECRET_KEY and the app fails closed if it is unset. Never commit session keys; the previous key is in history and must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Keep CORS and CSP restrictive

CORS origins come from the CORS_ALLOWED_ORIGINS allowlist instead of a wildcard, and script-src is 'self' only. Use external scripts or nonces rather than unsafe-inline.
<!-- /harness-remediation -->
