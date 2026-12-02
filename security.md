# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass user data through query_db's args tuple with ? placeholders (login, create_user); never format it into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-derived file paths

Resolve the target path and check it with relative_to() against the resolved per-user base directory before opening it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Do not build shell commands from request data

Run subprocess with an argv list and shell=False, and filter output in Python, so request values never reach a shell.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — No pickle on request data

Deserialize request payloads with json.loads and validate their shape; never call pickle.loads on user input.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

The Flask secret key comes from FLASK_SECRET_KEY, not source. Set it in every deployment, and rotate any key that was ever committed.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Restrict redirects to local paths

Route request-supplied redirect targets through _safe_redirect_target in auth.py, which allows only same-site relative paths and falls back to /.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Use a CORS origin allowlist

Cross-origin access is off by default. Add trusted origins to CORS_ALLOWED_ORIGINS instead of using a wildcard, and keep Vary: Origin.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep CSP free of unsafe-inline

script-src is 'self' only. Keep scripts in static files or use per-request nonces rather than re-adding unsafe-inline.
<!-- /harness-remediation -->
