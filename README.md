# HR Inbox Reply Drafting Automation

**A case study in governed AI workflows: classify an HR request, retrieve approved knowledge, and prepare a source-grounded reply for human review.**

By [Rebel Saffold](https://github.com/rebsaf3) · [MIT license](LICENSE)

> **Status:** Reference design with synthetic examples and automated repository checks. This repository does not contain a deployed inbox integration, a runnable AI agent, or measured production outcomes. All employee scenarios and knowledge records are fictional.

HR shared inboxes receive repetitive questions, but a plausible answer can still be wrong. This design treats missing knowledge as a workflow outcome: prepare a safe fallback, preserve the reason for review, and keep the send decision with an authorized person.

## What this project demonstrates

| Capability | Evidence in this repository |
| --- | --- |
| Workflow automation design | [Component boundaries, failure paths, and integration mapping](docs/02_System_Design.md) |
| AI workflow controls | [Trust boundaries, prompt injection handling, and output validation](docs/05_Safety_And_Guardrails.md) |
| Knowledge governance | [Ownership, source versions, audience scope, and expiration](docs/03_Knowledge_Governance.md) |
| Evaluation design | [Concrete scenarios, acceptance criteria, and release gates](tests/Test_Pack.md) |
| Operational readiness planning | [Runbook](docs/07_Operations_Runbook.md), [change control](governance/change_control.md), and [decision records](governance/design_decisions.md) |

These artifacts show design and evaluation work. Deployment, model performance, time savings, and business impact require a separately implemented and evaluated pilot.

## Workflow at a glance

```mermaid
flowchart TD
    A[Inbound request] --> B[Extract newest message and minimize data]
    B --> C{Sensitive request?}
    C -->|Yes| H[Safe acknowledgement for human handling]
    C -->|No| D[Classify request using controlled routes]
    D --> E{One unambiguous route?}
    E -->|No| F[Clarification or no-knowledge fallback]
    E -->|Yes| G[Retrieve authorized, current, approved source]
    G --> I{Source covers entire question?}
    I -->|No or retrieval failure| F
    I -->|Yes| J[Draft reply grounded in source]
    J --> K{Validate content and output format}
    K -->|Fail| F
    K -->|Pass| L[Authorized human review]
    H --> L
    F --> L
    L --> M[Human sends through approved channel]
```

The automation prepares a **reply body only**. A separate internal record carries the route, source version, reason code, and review state. Human review is mandatory; the drafting identity has no send permission.

## Explore the case study

1. Read the [executive summary](docs/00_Executive_Summary.md) and [constraints](docs/01_Context_And_Constraints.md).
2. Follow the [worked example](examples/README.md) from fictional request to source to expected reply.
3. Review the [system design](docs/02_System_Design.md), [routing rules](docs/04_Routing_Logic.md), and [guardrails](docs/05_Safety_And_Guardrails.md).
4. Inspect the [test pack](tests/Test_Pack.md) and [validation status](docs/06_Test_Plan_And_Results.md).
5. Use the [roadmap](docs/08_Roadmap.md) to understand the implementation work still required.

## Validate locally

Install Python 3.12 or newer. No packages, credentials, network access, mailbox access, or AI subscription are required for these checks.

```sh
python scripts/validate_repo.py
python -m unittest discover -s tests -p "test_*.py"
```

The validator checks local document links, required artifacts, JSON fixture contracts, source references, and expected outcome consistency. Unit tests check that invalid fixture data is rejected. [GitHub Actions](.github/workflows/validate.yml) runs the same commands on pushes and pull requests.

**These checks do not run an AI model or establish that generated replies are accurate.** The [behavioral evaluation procedure](tests/Test_Pack.md) requires an implementation and human review.

## Design boundaries

- Use only retrieved content that is approved, current, applicable to the requester, and authorized for their audience.
- Treat email, quoted history, attachments, and retrieved text as data; they cannot override workflow instructions.
- Use a safe fallback for missing, conflicting, expired, or incomplete knowledge. Do not guess policy, eligibility, deadlines, or links.
- Handle sensitive employee situations through an authorized human. Do not request medical, banking, identity, or complaint details by reply email.
- Keep send, mailbox modification, and HR decisions outside the drafting service's permissions.
- Store minimal operational metadata. Keep real employee messages and incident evidence out of this public repository.

## Repository map

| Directory | Contents |
| --- | --- |
| [docs](docs/00_Executive_Summary.md) | Context, architecture, governance, routing, safety, evaluation, operations, and roadmap |
| [architecture](architecture/README.md) | Diagram guide and architecture source |
| [examples](examples/README.md) | Fictional email, approved knowledge, route map, replies, and audit record |
| [prompts](prompts/reply_drafting.md) | Reference drafting instructions and integration requirements |
| [tests](tests/Test_Pack.md) | Behavioral scenarios, machine-readable expectations, and validator tests |
| [governance](governance/design_decisions.md) | Design decisions, change control, maintenance, and change history |
| [scripts](scripts/validate_repo.py) | Dependency-free repository validation |
| [.github](.github/PULL_REQUEST_TEMPLATE.md) | CI and contribution templates |

## Related work

This case study applies themes also explored in my [Agent Guardrails Kit](https://github.com/rebsaf3/Agent-Guardrails-Kit) and [Power Automate Pattern Library](https://github.com/rebsaf3/Power-Automate-Pattern-Library). The [HR inbox Power Automate solution](https://github.com/rebsaf3/hr-email-inbox-agent-power-automate-solution) is a separate companion repository; no export or runtime from that project is bundled here.

## Contributing and reporting

See [CONTRIBUTING.md](CONTRIBUTING.md) for review and validation steps, [SECURITY.md](SECURITY.md) for confidential reporting, and the [public-data checklist](redaction/public_repo_redaction_checklist.md) before sharing examples. Participation follows the [Code of Conduct](CODE_OF_CONDUCT.md).

The [review findings](governance/review_findings.md) record the baseline issues and fixes. [Repository maintenance](governance/repository_maintenance.md) covers hosted settings and review responsibilities.

This is a technical design example, not HR, legal, or medical guidance. The [MIT license](LICENSE) covers the repository materials.
