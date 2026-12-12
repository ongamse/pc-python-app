# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request data to query_db through its args tuple with ? placeholders; never format it into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell-or-pickle -->
### sec-no-shell-or-pickle — No shell strings or pickle on request data

Run subprocesses with an argv list and shell=False and filter output in Python; parse request payloads as JSON, never with pickle.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-validate-paths-redirects -->
### sec-validate-paths-redirects — Validate file paths and redirect targets

Resolve user-supplied path components and require them to stay inside the user's directory; allow only same-origin relative paths for redirects.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-config-from-env -->
### sec-config-from-env — Keep secrets and CORS origins in configuration

Read the Flask secret key from FLASK_SECRET_KEY and allowed CORS origins from CORS_ALLOWED_ORIGINS instead of literals or a wildcard; rotate any key that was ever committed.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep CSP free of unsafe-inline

Put scripts in static files or use a per-request nonce rather than re-adding 'unsafe-inline' to script-src.
<!-- /harness-remediation -->
