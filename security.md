# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request values to query_db through its args tuple with ? placeholders; never format them into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-containment -->
### sec-path-containment — Contain user-controlled file paths

Resolve the base directory and the target path, and require the target to stay inside the base (relative_to) before opening it; reject anything else.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shells

Run subprocesses with an argv list and shell=False, and do filtering in Python instead of building pipeline strings from request arguments.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Do not unpickle request data

Deserialize untrusted payloads with JSON and validate the resulting structure; never use pickle on request data.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-key-env -->
### sec-secret-key-env — Load the session key from the environment

app.secret_key comes from FLASK_SECRET_KEY, never a committed literal. A key that was ever committed lives in git history and must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Allowlist redirect destinations

Route any user-supplied redirect target through _safe_redirect_target in flask_webgoat/auth.py, which accepts only same-site relative paths.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — No wildcard CORS

Cross-origin consumers are configured through the ALLOWED_ORIGINS env var; the request Origin is echoed only on an exact match, with Vary: Origin.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep CSP script-src strict

script-src is 'self' without unsafe-inline, so put JavaScript in external files under static/ rather than inline in templates.
<!-- /harness-remediation -->
