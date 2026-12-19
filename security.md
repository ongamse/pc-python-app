# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-sql-bind -->
### sec-sql-bind — Bind SQL parameters

Values from requests must reach query_db() through ? placeholders and an args tuple, never through %-formatting or string concatenation.
<!-- /harness-remediation -->
