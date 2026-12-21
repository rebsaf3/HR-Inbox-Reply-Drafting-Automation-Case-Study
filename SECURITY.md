# Security and privacy reporting

This repository publishes a reference design, synthetic fixtures, and local validation tools. It does not operate an HR service or process employee mail. The current `main` branch is the maintained version; there are no supported deployed releases.

## Report privately

Do not put credentials, employee information, private URLs, or exploit details involving a real system in a public issue or pull request.

Use [GitHub private vulnerability reporting](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study/security/advisories/new), enabled and verified during the 2026-12-20 review. The repository Security tab also provides the reporting entry point. Its availability can change with repository settings. If it is unavailable, open a minimal issue asking [the maintainer](https://github.com/rebsaf3) for a private reporting method, without disclosing the finding or affected identities. No dedicated security mailbox or response SLA is currently advertised.

Useful private report details include the affected file/version, a synthetic reproduction, potential impact, and a suggested correction. Avoid collecting additional real personal data to demonstrate a problem.

## Accidental disclosure

If a public contribution exposes sensitive information, notify the maintainer privately where possible. Deleting the current file does not remove Git history, forks, caches, or workflow logs. The owner of an exposed credential should revoke it through their authorized process; maintainers should assess history/log cleanup and required privacy response. Do not copy the material into another issue.

## Boundaries

The checks in this repository verify document and fixture consistency. They are not a comprehensive secret scanner, penetration test, or assurance of AI safety. Implementers must evaluate their own integrations, authorization, model behavior, and data lifecycle before processing real employee requests.
