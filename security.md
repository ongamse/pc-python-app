# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request values through query_db's args tuple with ? placeholders (as login_and_redirect does); never format them into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-contain -->
### sec-path-contain — Contain user-controlled file paths

Resolve the target with Path.resolve() and reject anything not directly inside the resolved per-user directory before opening it, failing closed.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shells

Run external commands with a fixed argv and shell=False, and do any filtering in Python; never concatenate request data into a shell command string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Parse untrusted payloads with json.loads (plain data only) and return an error on malformed input instead of using pickle.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

app.secret_key comes from FLASK_SECRET_KEY, with a random per-process fallback; set it in deployments for stable sessions and never commit a literal key.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Route any redirect that uses user input through _safe_redirect_target in flask_webgoat/auth.py, which only allows same-site paths and falls back to /.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Keep CORS and CSP strict

CORS origins come from an exact-match CORS_ALLOWED_ORIGINS allowlist (no wildcard), and script-src stays 'self' without 'unsafe-inline'; put inline JS in static files or use nonces.
<!-- /harness-remediation -->
