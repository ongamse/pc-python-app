# Security

Security rules for this repository. Marked blocks are maintained by Harness remediation. Text outside those blocks is left as written.


<!-- harness-remediation:sec-no-shell-argv -->
### sec-no-shell-argv — Avoid shell for request-driven commands

Never build a shell string from request data. Run commands with an argv list and shell=False, and do any filtering or column extraction in Python.
<!-- /harness-remediation -->

<!-- harness-remediation:sec-csp-no-unsafe-inline -->
### sec-csp-no-unsafe-inline — Keep CSP script-src free of unsafe-inline

The app sets script-src 'self' because its templates have no inline scripts. Keep scripts in same-origin files, and use nonces if inline script is ever needed.
<!-- /harness-remediation -->
