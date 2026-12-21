# Change control

## Public repository changes

Use an issue or pull request to describe the problem, affected artifacts, intended behavior, and risks. Small editorial fixes need no separate issue. A maintainer reviews the diff, validation output, and public-data checklist before merge.

| Change | Required evidence |
| --- | --- |
| Editorial or navigation | Local links, repository validator, whitespace check |
| Source/route/prompt contract | Updated fixtures, expected outcomes, validator tests, consistent safety documentation |
| Behavioral claim | Actual implementation configuration, complete safety evaluation, reviewer record |
| CI or tooling | Local test run, restricted workflow permissions, no embedded credentials |

Update [change history](change_log.md) with what changed, validation performed, and remaining limitations. Do not fabricate results, approvals, issue IDs, or deployment evidence.

## Deployment changes in an adopting organization

This repository does not authorize a production release. The organization's change record must identify an owner, reviewer, affected source/prompt/route/model versions, evaluation evidence, privacy/access impact, rollout window, monitoring, and rollback plan.

1. Approve source accuracy and access scope with the HR content owner.
2. Pass affected cases plus the complete safety regression and integration tests.
3. Record last approved configuration and verify manual handling and kill switch.
4. Release to a bounded pilot with an authorized operator and available reviewers.
5. Verify supported/fallback/sensitive paths, durable handoff, no send access, and healthy monitoring.
6. Review fallback, rejection, and backlog changes before broader use.

## Rollback

On invention, disclosure, unsafe instructions, or unreliable handoff, disable generation or pause intake as the [runbook](../docs/07_Operations_Runbook.md) directs. Restore only currently approved and authorized sources/configuration. Re-evaluate the failure and obtain HR/operations approval before resuming. Keep employee evidence in restricted systems.
