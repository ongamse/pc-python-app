# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass user data to query_db through the args tuple with ? placeholders, never by formatting it into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

Request payloads are decoded with json.loads, a data-only format. pickle.loads on client input allows remote code execution.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — No shell for request-derived commands

Run subprocesses with an argv list and no shell, and filter output in Python. Never concatenate request data into a shell string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-confine-paths -->
### sec-confine-paths — Confine user-supplied file paths

Resolve the per-user base directory and the target path with Path.resolve(), and reject any path whose parent is not that directory before opening it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Redirect only to same-origin absolute paths via _is_safe_local_path in flask_webgoat/auth.py. It rejects //host, backslashes, control characters, schemes and hosts.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secrets-env -->
### sec-secrets-env — Supply the session key from the environment

app.secret_key is read from FLASK_SECRET_KEY, never committed. Rotate any key that was ever in git history.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Strict CORS and CSP headers

CORS origins come from the CORS_ALLOWED_ORIGINS allowlist (empty by default) with Vary: Origin, never *. The CSP uses script-src 'self' without unsafe-inline, so put new scripts in same-origin static JS files.
<!-- /harness-remediation -->
