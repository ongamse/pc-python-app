# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request data through the args parameter of query_db with ? placeholders instead of %-formatting SQL strings.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-containment -->
### sec-path-containment — Contain user-derived file paths

Resolve any user-supplied filename and check it stays inside the intended directory (Path.relative_to) before opening it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — No shell with request data

Run subprocesses with an argv list and shell=False, filter output in Python, and validate inputs against an allowlist.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Parse untrusted payloads with a data-only format such as JSON; pickle.loads on request data allows code execution.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-from-env -->
### sec-secret-from-env — Load secrets from the environment

Flask's secret_key comes from FLASK_SECRET_KEY and the app fails closed when unset; never commit a literal session key.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Redirect only to local paths

Route redirect targets through _safe_redirect_target in flask_webgoat/auth.py, which allows only same-site relative paths.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Keep CORS and CSP restrictive

CORS origins come from the CORS_ALLOWED_ORIGINS allowlist (never *), and the CSP stays at default-src 'self'; script-src 'self' with scripts kept in external files.
<!-- /harness-remediation -->
