# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

query_db already binds its args, so pass request values through the args tuple with ? placeholders instead of formatting them into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-shell-argv -->
### sec-shell-argv — Avoid the shell for subprocesses

Run subprocesses with an argv list and shell=False, allowlist user-supplied arguments, and do text filtering in Python rather than piping through grep/awk.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-user-paths -->
### sec-user-paths — Confine user-supplied file names

Sanitize request file names with secure_filename and confirm the resolved path sits inside the intended per-user directory before any file I/O.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Client-supplied serialized objects are parsed with json.loads (after base64url decoding where needed) with type checks and a 400 on malformed input, never pickle.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-redirect-allowlist -->
### sec-redirect-allowlist — Validate redirect targets

Pass redirect targets through _safe_redirect_target() in auth.py, which accepts only same-site relative paths and falls back to /status.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secrets-env -->
### sec-secrets-env — Keep secrets out of source

The Flask secret key comes from FLASK_SECRET_KEY; set it in deployment so sessions survive restarts, and rotate the previously committed key since it remains in git history.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Strict CORS and CSP headers

Set CORS origins only from the ALLOWED_ORIGINS allowlist (never a wildcard) and keep script-src limited to 'self'; put any JavaScript in external static files or use nonces instead of unsafe-inline.
<!-- /harness-remediation -->
