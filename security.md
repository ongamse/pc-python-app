# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Request values in login() and create_user() now go through ? placeholders and the args tuple of query_db, never string formatting. Pass every user-supplied value as a bound parameter.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-controlled file paths

The /message handler resolves the target path and requires it to stay inside the resolved per-user data directory (Path.resolve plus relative_to). Apply the same check to any path built from request data.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shell commands

grep_processes runs ps with a fixed argv and shell=False, and filters in Python. Never place request data in a shell string or hand it to grep or awk as a pattern.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Never unpickle request data

deserialized_descr parses base64-encoded JSON instead of using pickle.loads. Use a data-only format and validate it for any payload that comes from a client.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load signing keys from the environment

The Flask secret key is read from FLASK_SECRET_KEY with a random per-process fallback instead of a literal in source. Set it in deployment and rotate the old key, which remains in git history.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Allowlist redirect targets

login_and_redirect sends user-supplied URLs through _safe_redirect_target, which accepts only same-site relative paths and falls back to /. Route any new redirect target through it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-csp -->
### sec-cors-csp — Keep CORS and CSP strict

Cross-origin access is granted only to origins listed in CORS_ALLOWED_ORIGINS (no wildcard), and script-src is 'self' without unsafe-inline. Put new JavaScript in external same-origin files.
<!-- /harness-remediation -->
