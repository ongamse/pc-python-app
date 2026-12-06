# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request values through the args parameter of query_db so they are bound as ? placeholders; never format them into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-influenced file paths

Resolve the target path and require it to stay inside the intended base directory before reading or writing; this blocks '..', absolute paths and symlink escapes.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — No shell strings with request data

Run subprocesses with an argv list and shell=False, allowlist the user-supplied argument, and do any filtering in Python instead of shell pipelines.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Deserialize untrusted input with JSON and validate the result; pickle executes code on load.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

Read app.secret_key from FLASK_SECRET_KEY instead of committing a literal. Set it where sessions must survive restarts, and rotate any key that was ever committed.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Redirect only to local paths

Route redirect targets through _safe_local_url in auth.py, which accepts only single-slash same-site paths and falls back to '/'.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Use an origin allowlist for CORS

Add trusted origins through CORS_ALLOWED_ORIGINS; the request Origin is echoed only on exact match. Never use '*'.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep script-src free of unsafe-inline

Put JavaScript in static files, or add a per-request nonce, instead of re-adding 'unsafe-inline' to the Content-Security-Policy.
<!-- /harness-remediation -->
