# HR Inbox Reply Drafting Automation — Case Study

A reference case study for designing an HR shared-inbox workflow that drafts clear, consistent replies from approved knowledge while avoiding unsupported answers.

This repository is intended for HR teams, operations leaders, automation builders, and reviewers who need to understand both the user experience and the controls behind it.

> **Project status:** Public reference case study; sanitized and illustrative

## At a glance

| | |
|---|---|
| **Who is this for?** | HR operations teams, employee-support teams, automation builders, and risk reviewers |
| **What does it do?** | Classifies an inbound HR request, retrieves approved content, and drafts a reply for human review |
| **What will I find here?** | Design documentation, sanitized examples, guardrails, tests, and governance assets |
| **Can I use it directly?** | No; use it as a reference pattern to adapt to your own approved sources and mailbox |
| **Main technologies** | Email workflow automation, knowledge retrieval, classification, and human-in-the-loop review |

## Why this project exists

HR inboxes receive many repetitive questions, but a confident wrong answer can cause employee harm, create inconsistent treatment, or introduce legal and operational risk.

This case study shows how to design a workflow that improves response speed without allowing the system to invent policy, timelines, eligibility rules, or required steps.

The central design choice is simple: the workflow drafts only from approved content. When it cannot support an answer, it uses a safe fallback instead of guessing.

## What this project does

- Extracts the newest request from an inbound email.
- Classifies the request into a controlled category and optional subcategory.
- Retrieves approved content associated with that route.
- Drafts a reply body using only the retrieved content.
- Uses a no-knowledge response when the source is missing, unclear, or insufficient.
- Produces evidence that supports review, testing, and improvement.

## What this project does not do

- It does not send emails.
- It does not move messages or apply mailbox actions.
- It does not create or interpret HR policy.
- It does not provide legal advice or make employee decisions.
- It does not expose tenant identifiers, internal URLs, secrets, or proprietary policy content.

## Who should use this

This case study may be useful if you are:

- Evaluating HR inbox automation.
- Designing a grounded reply-drafting workflow.
- Establishing boundaries for employee-support agents.
- Building a test and review process for sensitive business automation.

It is not an import-ready tenant package. You will need to supply your own mailbox, approved knowledge sources, permissions, routing taxonomy, and human review process.

## Quick start

No connection to an HR tenant is required to review this repository.

Follow this path:

1. Read the [executive summary](docs/00_Executive_Summary.md).
2. Review the [system design](docs/02_System_Design.md).
3. Review the [safety and guardrails](docs/05_Safety_And_Guardrails.md).
4. Open the [sample email payload](examples/sample_email_payload.json).
5. Read the [test pack](tests/Test_Pack.md).
6. Review the [change-control process](governance/change_control.md).

## How it works

1. The workflow receives a new inbound email and extracts the newest request text.
2. It classifies the request for routing; classification is not an answer.
3. It retrieves the approved resource associated with the route.
4. It drafts a reply using only information supported by that resource.
5. If support is missing or ambiguous, it produces a no-knowledge reply.
6. It records routing and retrieval signals so the behavior can be reviewed.

## Example

An employee asks a question about an HR process, but the request is too vague to identify the applicable approved guidance.

The workflow does not fill the gap with general HR knowledge. It asks for the minimum missing detail or directs the employee to the confirmed next step, depending on what the approved content supports.

A short clarification is safer than a confident but unsupported policy answer. The workflow is designed to preserve trust while still reducing repetitive drafting work.

## Repository contents

| Location | Description |
|---|---|
| [docs/](docs/) | Executive summary, system design, safety model, and operating guidance |
| [architecture/](architecture/) | Architecture artifacts for understanding the workflow |
| [examples/](examples/) | Sanitized email payloads and reply examples |
| [tests/](tests/) | Test categories, expected outcomes, scoring, and fail conditions |
| [governance/](governance/) | Change-control and change-log documentation |
| [redaction/](redaction/) | Public-repository safety checklist |

## Configuration and customization

| Area | What to configure | Important constraint |
|---|---|---|
| Request taxonomy | Categories and subcategories | Keep routing separate from answering |
| Approved knowledge | Sources and content owners | Do not answer from sources that are not approved |
| Fallback behavior | No-knowledge and clarification messages | Make the next safe action explicit |
| Review process | Who reviews drafts and when | Keep human approval visible for sensitive topics |
| Monitoring | Retrieval failures, no-knowledge rate, and drift signals | Investigate sudden changes rather than normalizing them |

## Safety, privacy, and limitations

- Use only sanitized examples in public material.
- Do not place tenant identifiers, internal URLs, mailbox addresses, employee information, secrets, or proprietary policy text in this repository.
- Do not allow the workflow to infer policy from general knowledge.
- Require human review before a draft is sent.
- Disable drafting or force the fallback response if unsupported policy is detected.

## Testing and evaluation

The [test pack](tests/Test_Pack.md) should verify correct routing, approved-content use, no invention of policy or requirements, safe handling of vague or unsupported requests, clean reply-body output, and automatic failure when the workflow claims certainty without source support.

## Current status and roadmap

### Current status

This is a sanitized design case study. It demonstrates the workflow, controls, examples, and evaluation approach without connecting to a real HR environment.

### Planned improvements

- Add a small set of end-to-end walkthroughs with sanitized inputs and outputs.
- Add an architecture diagram showing the review and fallback paths.
- Add guidance for measuring drafting quality and reviewer effort.

## Related projects and resources

- [Agent Guardrails Kit](https://github.com/rebsaf3/Agent-Guardrails-Kit) — Reusable standards for grounded, auditable business agents.
- [HR Email Inbox Agent Power Automate Solution](https://github.com/rebsaf3/hr-email-inbox-agent-power-automate-solution) — Reference implementation structure.
- [Finance Agent Cash Forecasting Case Study](https://github.com/rebsaf3/Finance-Agent-Cash-Forecasting-Case-Study) — A similar governed pattern in finance operations.

## Support and contribution

For questions or suggestions, open an [issue](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study/issues) with the relevant scenario, expected behavior, and observed behavior.

## License

HR Inbox Reply Drafting Automation Case Study is licensed under the [MIT License](LICENSE).
