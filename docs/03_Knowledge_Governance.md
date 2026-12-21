# Knowledge governance

## Ownership

| Role | Responsibility |
| --- | --- |
| HR content owner | Approves facts, applicability, and employee instructions |
| Workflow maintainer | Maintains routes, prompts, validators, and versioned configuration |
| HR reviewer | Verifies every draft and handles sensitive cases |
| Operations owner | Monitors retrieval, backlog, incidents, and rollback |
| Privacy/security owner | Approves permissions, processing boundaries, and retention |

Assign actual owners and backups in the deployment environment; do not publish internal contacts here.

## Required source metadata

Each source has a stable ID, immutable version, category, title, owner role, approval state, publication state, effective date, review-due date, audience scopes, approved employee link, and content text. The synthetic contract is [approved_knowledge.json](../examples/approved_knowledge.json).

A source is usable only when approved, published, effective at evaluation time, within its review period, and authorized for the requester's audience. Use a trusted clock, not an email-supplied date. Missing metadata blocks use. Cached copies require current authorization and lifecycle validity; otherwise fall back.

## Lifecycle

Draft → reviewed → approved → published → retired. Editing published content creates a new version requiring approval. Retirement and access revocation invalidate caches. Store the source version on every draft.

Do not blend conflicting sources. The content owner resolves conflicts before drafting resumes. Source presence is insufficient: content must cover every substantive question part, including location or worker-group applicability.

## Review and change procedure

1. Content owner proposes changes with scope and reason in an authorized internal system.
2. A second authorized reviewer approves facts, audience, effective date, and links.
3. Maintainer updates mappings and evaluates affected scenarios plus the full safety regression set.
4. Operations publishes through [change control](../governance/change_control.md), validates retrieval, and records evidence.
5. Monitor fallback and reviewer-edit rates; restore an approved configuration or disable an unsafe route.

## Public fixture policy

Source records here are invented test material. Owner and approval fields simulate a contract, not real HR approval. Fixture dates use a fixed evaluation date for reproducibility. Production retrieval uses actual current time and organizational approval records.
