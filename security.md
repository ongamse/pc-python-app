# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request values to query_db through its args tuple with ? placeholders; never build SQL with %-formatting or concatenation.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-influenced file paths

Resolve the target path and verify it stays inside the fixed per-user base directory (Path.relative_to) before opening it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Never put request data in a shell string

Run subprocesses with a fixed argv list and shell=False, and do any filtering in Python rather than through grep/awk pipelines.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Do not unpickle request data

Deserialize untrusted input only with data-only formats such as JSON; never use pickle on values that come from a request.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

The Flask secret key comes from FLASK_SECRET_KEY, never from source. Rotate any key that was ever committed, since it remains in git history.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Use _safe_redirect_target in auth.py for any redirect built from user input; it allows only same-site relative paths and falls back to /.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Use an exact-match CORS allowlist

Allowed origins come from CORS_ALLOWED_ORIGINS, with no wildcard. Echo Origin only on an exact match and add Vary: Origin.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep script-src free of unsafe-inline

Put any new inline JavaScript in an external static file or use a per-request nonce instead of re-adding unsafe-inline.
<!-- /harness-remediation -->
