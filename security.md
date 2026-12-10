# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Queries that take request data (login, create_user) use ? placeholders and pass a params tuple to query_db, which forwards it to sqlite3. Never build SQL with % formatting or concatenation.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-file-path-confine -->
### sec-file-path-confine — Confine user-named files

Filenames from requests go through werkzeug.utils.secure_filename, and the resolved path must sit directly under the per-user data directory before it is opened.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell -->
### sec-no-shell — Keep request data out of shells

Run external programs with a fixed argv list and shell=False, and filter their output in Python. Never concatenate request parameters into a shell string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-deserialize -->
### sec-safe-deserialize — Never unpickle request data

Untrusted payloads are parsed as JSON, not with pickle. Use a data-only format for anything that crosses the request boundary.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secret-env -->
### sec-secret-env — Load secrets from the environment

The Flask secret key comes from FLASK_SECRET_KEY, with a random per-process fallback and no committed literal. Set it in every deployment, and rotate any key that was ever committed.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-safe-redirect -->
### sec-safe-redirect — Allowlist redirect targets

Redirects built from user input go through _safe_redirect_target in flask_webgoat/auth.py, which only accepts same-site paths and falls back to /.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-http-headers -->
### sec-http-headers — Keep CORS and CSP strict

The after_request hook sends no CORS header unless the Origin is in the CORS_ALLOWED_ORIGINS allowlist, never *. The CSP uses script-src 'self' with no unsafe-inline, so keep scripts in same-origin files.
<!-- /harness-remediation -->
