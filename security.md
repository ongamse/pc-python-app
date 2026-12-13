# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request data to query_db through the args tuple with ? placeholders, never through string formatting, as login() and create_user() now do.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-containment -->
### sec-path-containment — Contain user-influenced file paths

Resolve any path built from a user-supplied filename and reject it unless it stays inside the resolved per-user data directory (Path.relative_to).
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shells

Run subprocesses with an argv list and shell=False, and do filtering in Python, so request values never reach a shell string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-json-not-pickle -->
### sec-json-not-pickle — Never unpickle request data

Decode client-supplied structured data with json.loads, not pickle.loads, and return an error on malformed input.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-env-secrets -->
### sec-env-secrets — Load secrets from the environment

The Flask secret_key comes from FLASK_SECRET_KEY and the app fails closed when it is unset; never commit a replacement value.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Route user-controlled redirect targets through _safe_redirect_target() in auth.py, which only allows same-origin relative paths and falls back to /.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Keep CORS and CSP restrictive

Add trusted origins through CORS_ALLOWED_ORIGINS instead of a wildcard, and keep script-src at 'self' with external scripts or a per-request nonce rather than unsafe-inline.
<!-- /harness-remediation -->
