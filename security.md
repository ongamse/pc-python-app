# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-no-shell-request-data -->
### sec-no-shell-request-data — Keep request data out of shells

Endpoints that need process information run a fixed argv list with shell=False and filter the output in Python, so request values never reach a shell.
<!-- /harness-remediation -->
