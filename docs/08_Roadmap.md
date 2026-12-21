# Roadmap and implementation status

Published artifacts and implementation work are separate. No delivery dates or production commitments are implied.

| Stage | Status | Exit criteria |
| --- | --- | --- |
| Reference design | Documented | Consistent architecture, controls, ownership, decisions, runbook |
| Public evidence and maintenance | Included | Traceable synthetic example, scenarios, validator, tests, templates, CI definition |
| Executable workflow prototype | Not included | Intake, normalization, routing, authorized retrieval, drafting, validation, durable queue; no send access |
| Behavioral/integration evaluation | Not executed | All scenarios/repeated AI runs pass; permissions, failure recovery, idempotency verified |
| Controlled pilot | Not started | Owners, privacy approval, bounded scope, reviewer capacity, baseline, rollback approval |
| Expansion | Future decision | Pilot evidence supports categories, languages, or case-management integration |

## Next implementation priorities

1. Establish a narrow approved category set and actual source ownership.
2. Build a synthetic-only prototype with a provider adapter and fail-closed gates.
3. Test extraction, authorization, expiry, timeout, duplicates, and queue recovery.
4. Evaluate against the [test pack](../tests/Test_Pack.md); retain actual outputs and scoring.
5. Pilot after operational/privacy approval; publish results only when supported and safe to share.

Multilingual support, attachments, role-specific content, and historical context need new requirements and evaluations. Autonomous send and individual HR decisions remain outside scope.
