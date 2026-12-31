# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request data to query_db through its args parameter with ? placeholders; never format it into the SQL string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-resolve -->
### sec-path-resolve — Resolve user-derived file paths

Resolve any filename built from request data and require its parent to equal the resolved base directory before opening it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shell commands

Run subprocesses with a fixed argv list and shell disabled, and process user-supplied values in Python code.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Deserialize request data as JSON

Never use pickle or other unsafe loaders on request data; decode a data-only format such as JSON and return 400 on malformed input.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-env-secrets -->
### sec-env-secrets — Load secrets from the environment

Read the Flask secret key from FLASK_SECRET_KEY and fail closed when it is unset; never commit key material.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Route user-supplied redirect targets through _safe_redirect_target in flask_webgoat/auth.py, which only allows same-site absolute paths.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Use a CORS origin allowlist

Echo the request Origin only when it is listed in CORS_ALLOWED_ORIGINS; do not use the * wildcard.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep CSP free of unsafe-inline

Keep script-src at 'self', put scripts in external static files, and use nonces if inline script is ever required.
<!-- /harness-remediation -->
