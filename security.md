# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Pass request values through query_db's args tuple with ? placeholders; never %-format or concatenate them into the query string.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-no-shell-or-unpickle -->
### sec-no-shell-or-unpickle — No shell or pickle on request data

Run subprocesses with an argv list and shell=False, filtering output in Python. Parse client payloads with json.loads, never pickle.loads.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-path-and-redirect-allowlist -->
### sec-path-and-redirect-allowlist — Contain file paths and redirects

Resolve user-influenced file paths and require relative_to the per-user directory. Route redirect targets through _safe_redirect_target, which only allows same-site single-slash paths.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-secrets-from-env -->
### sec-secrets-from-env — Load secrets from the environment

The Flask secret key comes from FLASK_SECRET_KEY; never commit key material. The previous key is in git history and must be rotated.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-response-headers -->
### sec-response-headers — Keep CORS and CSP strict

CORS origins come from the ALLOWED_ORIGINS allowlist, never '*'. Keep script-src 'self' and put JS in external static files instead of re-adding 'unsafe-inline'.
<!-- /harness-remediation -->
