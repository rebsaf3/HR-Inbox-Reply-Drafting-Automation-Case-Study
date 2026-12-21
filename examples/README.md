# Synthetic worked example

All identities, IDs, links, and source text here are invented. `example.com` and its subdomains are demonstration addresses, not working HR services. Do not enter personal information into example links.

## Grounded path

1. [sample_email_payload.json](sample_email_payload.json) asks only where to submit a time-off request. `newest_message_text` is already normalized for this example; an actual intake adapter must extract it safely.
2. [routing_map.json](routing_map.json), version `1.0.0`, maps `time_off_submission` to `SYNTHETIC-TIME-OFF-001`.
3. [approved_knowledge.json](approved_knowledge.json) provides source version `1.0.0`, a fictional approved link, lifecycle fields, and the `demo_employees` audience. Evaluate at the fixed fixture time, not today's date.
4. The source covers the whole question. [sample_reply_body.txt](sample_reply_body.txt) gives only the submission location and the exact source link. It adds no notice period, eligibility, or approval promise.
5. [sample_audit_record.json](sample_audit_record.json) records source/configuration versions, outcome, reason, and pending review separately. It is a hand-authored expected record, not a captured runtime log. `send_performed` is false.
6. An authorized reviewer must verify the draft before manually sending. No send connector or mailbox action is included.

## Fallback paths

| Scenario | Reply example | Required outcome |
| --- | --- | --- |
| Source cannot support the full question | [no_knowledge_reply.txt](no_knowledge_reply.txt) | `NO_KNOWLEDGE` |
| Routine request is too vague | [clarification_reply.txt](clarification_reply.txt) | `CLARIFICATION` |
| Sensitive situation or individual decision | [human_review_reply.txt](human_review_reply.txt) | `HUMAN_REVIEW` |

If the question also asks how far in advance to apply, the sample source cannot answer it: use no-knowledge fallback for the complete request. Do not silently omit the missing answer or improvise a customary deadline. The source deliberately omits those policy facts.

## Contract boundaries

These JSON files are fixtures, not connector payloads or an implementation. `audience_scope` is a pre-established test assumption; production must derive authorization from trusted identity/context, never from an email field. The fixed dates make tests reproducible; real retrieval uses the actual trusted current time. Approval metadata here is fictional.

The [validator](../scripts/validate_repo.py) checks the fixture contract and reference consistency, while the [test pack](../tests/Test_Pack.md) defines behavioral evaluation for an implementation. Neither the example reply nor an expected outcome is a measured model result.
