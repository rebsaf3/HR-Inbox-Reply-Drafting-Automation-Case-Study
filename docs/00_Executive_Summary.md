# Executive summary

## Problem and proposed response

HR shared inboxes combine repetitive service questions with sensitive employee situations. Drafting can reduce repetitive work, but unsupported policy statements can mislead employees. The proposed workflow retrieves approved knowledge before preparing a reply and uses an explicit fallback whenever it cannot support the answer.

The deliverable is a reference design, synthetic evidence set, and evaluation plan. There is no deployed service or production performance report in this repository.

## Design contribution

The case study connects automation design with AI governance across the workflow:

1. Separate request classification from policy answering.
2. Gate retrieval on content approval, audience authorization, applicability, version, and review date.
3. Require enough evidence to answer every substantive part of the request.
4. Separate employee-facing text from internal routing and audit metadata.
5. Preserve a mandatory human review and send boundary.
6. Make changes reviewable through explicit acceptance criteria and rollback procedures.

See [system design](02_System_Design.md), [design decisions](../governance/design_decisions.md), and the [worked example](../examples/README.md) for evidence of these choices.

## Intended value and measurement

| Intended benefit | Future pilot measurement |
| --- | --- |
| Less repetitive drafting work | Median active handling time against a manual baseline for comparable categories |
| More consistent responses | Reviewer acceptance rate and substantive edit rate by category |
| Better source traceability | Fraction of drafts with valid source IDs and versions |
| Safer uncertainty handling | Correct fallback rate, unsupported-claim rate, sensitive-case routing accuracy |
| Visible knowledge gaps | Fallback reasons grouped by topic, without employee message content |

No time savings, accuracy percentages, adoption figures, or financial returns have been measured here. A pilot must record its sample, baseline, environment, reviewer method, and limitations before reporting benefits.

## Adoption decision

Use this design to discuss workflow boundaries, knowledge readiness, and evaluation criteria. Before a pilot, assign content and operational owners, approve data processing and retention, implement least-privilege integrations, and pass the [behavioral test pack](../tests/Test_Pack.md). Deployment readiness is tracked in the [roadmap](08_Roadmap.md).
