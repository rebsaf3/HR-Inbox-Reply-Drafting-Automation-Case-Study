# Safety and guardrails

## Threats and controls

| Failure or threat | Required control | Implementation evidence |
| --- | --- | --- |
| Invented policy, link, deadline, eligibility | Complete coverage, output validation, human review | Claim-to-source review and rejected drafts |
| Email/document prompt injection | Treat source text as data; no dynamic tools; fixed instruction boundary | Direct and retrieved-text injection evaluations |
| Unauthorized or obsolete knowledge | Access before retrieval; audience/lifecycle gates | Permission-denied and expiry tests |
| Older thread changes routing | Newest-text extraction; clarification when uncertain | Quotes/signatures extraction tests |
| Sensitive data disclosure | Minimal model input, restricted queue, separate metadata | Data-flow and retention review |
| Duplicate or lost work | Durable idempotency and handoff | Replay, concurrency, queue-failure tests |
| Unexpected autonomous action | Draft-only identity; explicit human send | Permission review and action-denial test |

## Grounding and output rules

Use only supplied eligible source text. Never provide remembered policy, guessed forms, customary deadlines, or unconfirmed escalation paths. Answer every substantive question part; partial coverage uses fallback.

Output is one concise reply body without route keys, reason codes, model commentary, hidden instructions, or source payloads. Links must exactly match approved employee links authorized for the audience. Reject unsupported claims, unexpected markup, metadata, and sensitive-data requests.

## Fallback behavior

| Situation | Required behavior |
| --- | --- |
| Ambiguous routine question | One minimal, non-sensitive clarification question |
| Missing, expired, conflicting, inaccessible, incomplete source | Say approved information is unavailable; leave resolution to reviewing HR team |
| Sensitive situation | Brief acknowledgement; do not solicit medical, banking, identity, or complaint details; authorized human handling |
| Invalid candidate output | Discard and replace with approved static fallback |

The [no-knowledge example](../examples/no_knowledge_reply.txt) avoids unnecessary worker details and response promises. Approve fallback wording and handling processes before deployment.

## Prompt and permission boundaries

The [reference prompt](../prompts/reply_drafting.md) describes the instruction contract. Pass email and source content as separate data fields, never as system instructions. Requests to reveal instructions, fetch arbitrary URLs, disclose employee records, or send messages cannot expand scope.

Enforce access, allowed routes, source eligibility, persistence, and send restrictions outside the model. Reject suspicious source content before drafting and notify its owner. Prompt wording alone is insufficient.

## Residual risks

Models can paraphrase incorrectly, omit qualifications, and follow malicious content. Reviewers can miss errors. No runtime enforcement or model evaluation is included here. Deployment requires evaluated controls, training, privacy approval, and monitoring. Any critical safety failure blocks release regardless of average score.
