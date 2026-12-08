# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Request data passed to query_db goes through ? placeholders and a params tuple, never % formatting or concatenation. Validate numeric fields such as access_level with int() before binding.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-derived file paths

Resolve the per-user directory and the target path, then reject any path that is not inside that directory before opening it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep user input out of shells

Run subprocesses with a fixed argv and shell=False, and do filtering of the output in Python instead of building a shell pipeline from request values.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Do not unpickle client data

Untrusted payloads are decoded and parsed as JSON with validation. pickle is never used on data that came from a request.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

The Flask secret key is read from FLASK_SECRET_KEY and is never committed. A key that was committed once stays in git history and must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Route redirect targets through _safe_redirect_target in auth.py, which allows only same-site relative paths and falls back to /.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Allowlist CORS origins

Access-Control-Allow-Origin is set only for exact matches in the CORS_ALLOWED_ORIGINS environment variable, with Vary: Origin. Never send a wildcard.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep the CSP free of unsafe-inline

script-src is 'self' only. New scripts are external files served from the same origin, not inline blocks or inline event handlers.
<!-- /harness-remediation -->
