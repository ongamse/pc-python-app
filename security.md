# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request values to query_db through its args tuple with ? placeholders; never build SQL with string formatting (auth.login, users.create_user).
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell-or-pickle -->
### sec-no-shell-or-pickle — No shell strings or pickle on request data

Run external programs with a fixed argv and shell=False and filter output in Python, and parse request payloads with json rather than pickle.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-and-redirect-containment -->
### sec-path-and-redirect-containment — Contain file paths and redirect targets

Resolve user-named files and require them to sit inside the per-user data directory; only redirect to same-site absolute paths via _is_safe_local_path.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secrets-from-env -->
### sec-secrets-from-env — Load secrets from the environment

Read app.secret_key from FLASK_SECRET_KEY instead of committing it; a key that was in git history must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-browser-headers -->
### sec-browser-headers — Keep CORS and CSP strict

Allow cross-origin access only for origins listed in CORS_ALLOWED_ORIGINS and keep script-src 'self'; put any new JavaScript in external static files rather than re-adding unsafe-inline.
<!-- /harness-remediation -->
