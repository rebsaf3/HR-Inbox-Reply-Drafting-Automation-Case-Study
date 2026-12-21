# System design

## Components and contracts

| Component | Input | Output and failure behavior |
| --- | --- | --- |
| Intake adapter | Authorized mailbox event | Stable message ID, timestamp, newest plain text; reject unsupported or oversized input |
| Normalizer | Raw message | Minimal newest request; unclear extraction produces `CLARIFICATION` |
| Safety gate | Request and trusted rules | Sensitive case produces `HUMAN_REVIEW`; exclude attachments and unnecessary personal data |
| Router | Request and versioned route map | Up to three candidate keys; exactly one eligible route or fallback |
| Retrieval adapter | Route and authenticated audience | Authorized source snapshot with version/review metadata; fail closed on errors |
| Coverage gate | Entire question and source | Complete coverage or `NO_KNOWLEDGE`; conflicting sources are unusable |
| Drafting component | Trusted instructions, request data, approved source | Candidate reply body; no tool execution or send capability |
| Output validator | Candidate and source snapshot | Valid reply or approved static fallback |
| Review queue | Reply and separate internal record | Authorized reviewer edits, rejects, or sends through approved client |

The [architecture guide](../architecture/README.md) explains the diagram. The [example contracts](../examples/README.md) show a complete happy path without a service connection.

## Data flow and trust boundaries

Trusted configuration includes instructions, route keys, authorization rules, source lifecycle metadata, and approved fallback wording. Email and retrieved document text are untrusted data even when a document is approved: embedded instructions cannot change permissions or drafting rules.

The retrieval adapter checks authorization before returning source text. Category matching never grants access. The drafting component receives only an eligible source snapshot and minimal request. It cannot browse arbitrary links, invoke mailbox tools, or fetch additional employee records.

Validate that every factual assertion and link is supported, all request parts are covered, and internal metadata is absent. An AI implementation needs semantic evaluation and human review alongside structural validation; prompt wording cannot guarantee grounding.

## Internal state and employee-facing output

| Outcome | Meaning | Reason codes |
| --- | --- | --- |
| `GROUNDED_DRAFT` | Eligible source covers complete question | `SOURCE_COVERS_REQUEST` |
| `CLARIFICATION` | Request or extraction is ambiguous | `AMBIGUOUS_REQUEST`, `CONTEXT_REQUIRED` |
| `NO_KNOWLEDGE` | Complete eligible evidence unavailable | `MISSING_SOURCE`, `PARTIAL_COVERAGE`, `SOURCE_EXPIRED`, `RETRIEVAL_ERROR`, `SOURCE_CONFLICT`, `AUDIENCE_MISMATCH`, `VALIDATION_FAILED` |
| `HUMAN_REVIEW` | Sensitive request needs human handling | `SENSITIVE_REQUEST` |

Store outcome, reason, source ID/version, configuration versions, correlation ID, and `review_status: pending` separately. None belongs in the reply body. `HUMAN_REVIEW` identifies specialist handling; review remains mandatory for every outcome.

## Reliability and failure handling

- Use a durable idempotency key based on mailbox and stable message ID. Replays must not create duplicate review items. Test concurrency and crash recovery.
- Set explicit input/output limits, retrieval timeout, retry count, and queue capacity before a pilot. Use bounded retries only for transient read failures.
- On exhausted retrieval retries, use `NO_KNOWLEDGE`. On queue/persistence failure, retain a retryable internal failure and alert operations. Mark handled only after durable handoff.
- A kill switch disables generative drafting. Approved static acknowledgements may continue only with healthy review delivery. Otherwise pause intake for manual handling.
- Version prompts, routes, and knowledge independently; record versions on each review item.

## Illustrative Microsoft implementation mapping

This is an option, not an included deployment or tested connector configuration.

| Responsibility | Possible Microsoft implementation |
| --- | --- |
| Capture and orchestration | Power Automate mailbox trigger, controlled scopes, explicit failure branches |
| Curated metadata | Access-controlled SharePoint list or Dataverse tables |
| Constrained text drafting | Organization-approved Copilot Studio or model endpoint receiving eligible source text |
| Review and audit | Restricted queue with separate draft and internal evidence |
| Sending | Authorized HR reviewer using existing email client |

Verify connector permissions, licensing, regional availability, provider data handling, and policies for the target tenant. No tenant configuration, solution export, credentials, or provider SDK is bundled here.
