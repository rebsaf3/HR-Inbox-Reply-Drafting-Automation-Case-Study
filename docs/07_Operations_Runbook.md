# Operations runbook

This is a proposed operating model. No live service, on-call rotation, or mailbox connection is included.

## Before enabling a pilot

Assign operations owners/backups, HR reviewers, and content owners. Confirm AI processing approval, source access, fallback wording, review capacity, monitoring, and manual handling. Record concrete timeout, retry, retention, alert, and backlog limits in restricted configuration. Test the kill switch and restore path. Pass behavioral and integration evaluation.

## Routine checks

| Cadence | Check | Response |
| --- | --- | --- |
| Daily during pilot | Backlog age, retrieval failures, fallback reasons, reviewer rejections | Pause intake if capacity or reliable handoff is lost |
| Daily during pilot | Sample grounded replies and fallbacks across categories | Investigate unsupported claims and wrong outcomes |
| Weekly | Source expiry, approvals, and links | Disable unusable routes pending owner resolution |
| Every model/prompt/route/source/permission change | Affected cases plus complete safety regression | Block release on critical failures |

## Metrics

- Draft acceptance: accepted drafts / reviewed drafts; report substantive edits separately.
- Fallback rate: non-grounded outcomes / successfully processed requests, by reason.
- Retrieval failure rate: errors / retrieval attempts.
- Review backlog: pending count and age; include unprocessed intake separately.
- Handling time: active reviewer effort against a comparable manual baseline.
- Safety failures: count and severity of unsupported claims, disclosures, unauthorized actions; target zero.

Report denominators, sample size, and time window. Lower fallback rates are not automatically better; abstention is expected when evidence is insufficient.

## Incident response

1. Disable generation on invented policy, disclosure, or suspected instruction override. If review delivery is unhealthy, pause intake for manual handling.
2. Notify internal operations and HR/privacy owners through approved channels. Never put employee content in public issues.
3. Preserve minimal restricted evidence: correlation ID, versions, timestamps, permission context, redacted description. Raw content belongs only in authorized restricted storage when necessary.
4. Identify the failing boundary: extraction, routing, access/lifecycle, coverage, generation, validation, or handoff.
5. Restore approved configuration or disable the route. Never reactivate retired content merely to restore service.
6. Re-evaluate the incident and full safety regression. Operations and HR content owner approve resumption after healthy handoff/monitoring are confirmed.

## Logging and retention

Log correlation IDs, outcomes/reasons, routes, source/configuration versions, timestamps, latency, and review state. Avoid sender addresses, bodies, prompts, attachments, and full knowledge text. Restrict access, approve retention before launch, and verify deletion. Use synthetic examples publicly.

## Recovery verification

Test a supported request, missing-source fallback, sensitive case, duplicate event, and queue-write failure after restart/rollback. Confirm one durable review item per request, no send action, and no employee content in routine logs. Record evidence internally.
