# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Request data goes through the args tuple of query_db, never into the query string, so sqlite3 binds it as a parameter.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-confine -->
### sec-path-confine — Confine user-derived file paths

Resolve the path with pathlib and require relative_to() the user's data directory; reject anything that escapes it.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Do not build shell commands from request data

Run subprocess with an argv list and shell=False, validate input against an allowlist, and filter output in Python.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-pickle -->
### sec-no-pickle — Do not unpickle request data

Parse request-supplied payloads with a data-only format such as json.loads, never pickle.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

The Flask secret key comes from FLASK_SECRET_KEY; never commit key material. A key that was committed must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Validate redirect targets

Use _is_safe_redirect_target in auth.py so redirects only go to same-site relative paths.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-cors-allowlist -->
### sec-cors-allowlist — Use an explicit CORS allowlist

Add trusted origins through CORS_ALLOWED_ORIGINS; never answer with a wildcard origin.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-inline -->
### sec-csp-no-inline — Keep CSP script-src free of unsafe-inline

Serve new JavaScript from external files under /static instead of inline blocks or handlers.
<!-- /harness-remediation -->
