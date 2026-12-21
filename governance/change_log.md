# Change log

## 2026-12-20 — Public portfolio review and reference-design refresh

Refreshed the README and all design documents to emphasize automation, governed AI workflows, and evidence-based evaluation. Corrected unsupported example guidance, required human review consistently, and documented source eligibility, trust boundaries, failure handling, ownership, and recovery.

Added a traceable synthetic knowledge/request/reply/audit set, 16 behavioral scenarios, a reference prompt, design decisions, review findings, maintenance guidance, contribution forms, security reporting, formatting conventions, and a Windows/Linux CI definition. Replaced the incomplete PNG with editable Mermaid source. Named the existing author in the MIT notice.

Validation performed locally:

- Offline validator: 24 Markdown documents, 97 local file links, five JSON fixtures, and 16 expected behavioral scenarios checked for consistency.
- Unit tests: 25 passed; these test fixture rejection and link checks, not AI-generated replies.
- Markdown lint: all 24 Markdown files passed with `markdownlint-cli2` 0.25.0.
- YAML: all five configuration files parsed; triggers, read-only permissions, and Windows/Linux matrix verified.
- Workflow lint: `actionlint` 1.7.12 passed. Download checksum verified before use.
- Targeted credential-pattern review: no matches across 46 current text files and 44 historical text snapshots from four reachable commits. Patterns covered common private-key headers, GitHub/Slack tokens, and AWS access IDs; this was not a comprehensive secret audit.
- Patch whitespace: `git diff --check` passed.

Updated the hosted About description and six topics, and enabled private vulnerability reporting. Existing secret scanning and push protection were retained. Classic main-branch protection was absent at review; required CI checks need configuration after the new workflow is published and observed. Organization rulesets were not comprehensively audited.

Behavioral/model evaluation and deployment were not performed. Publication and hosted CI status are recorded in GitHub commit history and Actions runs; the local validation above does not establish hosted CI success.

## 2026-02-07 — Initial public case study pack

Original historical entry preserved from the baseline: public case-study content created; test result recorded as not applicable. This refresh does not independently verify the original publication date.
