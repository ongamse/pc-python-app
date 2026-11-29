# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

query_db() in flask_webgoat/__init__.py binds its args, so pass request values through that args tuple with ? placeholders. Never format user data into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-containment -->
### sec-path-containment — Verify file paths stay inside the user directory

Resolve the per-user directory and the target path, then reject any target that is not inside the user directory. Do this before opening any user-named file.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-subprocess-argv -->
### sec-subprocess-argv — Run subprocesses without a shell

Call subprocess with a fixed argv list and shell=False, and do filtering in Python. Never concatenate request data into a shell string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Parse request payloads with a data-only format such as JSON and return 400 on malformed input. pickle.loads on request data allows remote code execution.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-from-env -->
### sec-secret-from-env — Load secrets from the environment

The Flask secret key comes from FLASK_SECRET_KEY, never from source. Rotate any key that was ever committed, since it stays in git history.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Use _is_safe_redirect_target in flask_webgoat/auth.py before redirecting to a request-supplied URL. It accepts only same-origin relative paths.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Allowlist CORS origins

run.py echoes the request Origin only when it exactly matches CORS_ALLOWED_ORIGINS, and ignores a wildcard entry. Add origins through that variable instead of reintroducing '*'.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep CSP free of unsafe-inline

The Content-Security-Policy in run.py uses 'self' sources only. Put new scripts and styles in static files rather than inline.
<!-- /harness-remediation -->
