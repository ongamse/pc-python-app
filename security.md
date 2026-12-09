# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass user data through query_db's args parameter with ? placeholders; never format request values into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-contain -->
### sec-path-contain — Contain user-derived file paths

Resolve any user-derived path and require it to be a direct child of the intended directory before open().
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep user input out of shells

Run commands with a fixed argv and shell=False, and filter output in Python instead of interpolating request values into a shell pipeline.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Parse untrusted payloads with json.loads (data only) and return an error on malformed input; do not use pickle on request data.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

Read the Flask secret key from FLASK_SECRET_KEY instead of source; the previously committed key remains in git history and must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Redirect only to same-site relative paths using _is_safe_redirect_path in flask_webgoat/auth.py; reject absolute, scheme-relative, backslash and control-character URLs.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Keep CORS and CSP restrictive

Allow cross-origin access only for origins listed in CORS_ALLOWED_ORIGINS (never '*'), and keep CSP script-src to 'self' with scripts served as external files.
<!-- /harness-remediation -->
