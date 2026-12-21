# Context and constraints

## Users and scope

Employees need clear service information; HR reviewers need drafts they can verify; content owners need control over policy changes; operators need actionable failure signals. The initial scope is routine informational questions with an approved source covering the complete question.

Employee eligibility decisions, payroll changes, medical interpretation, legal advice, investigations, attachments, and automated sending are outside the drafting scope. Sensitive requests receive a safe acknowledgement for human review rather than an automated substantive answer.

## Requirements

| ID | Requirement | Evidence or evaluation |
| --- | --- | --- |
| R1 | Answer only from authorized, approved, current content | Knowledge metadata and cases 001, 004, 007–010, 013, 016 |
| R2 | Human review before every send; drafting identity cannot send | System boundary and deployment permission review |
| R3 | Use newest inbound request; unclear extraction needs clarification | Cases 005 and 012 |
| R4 | Return one reply body with metadata stored separately | Example reply and case 015 |
| R5 | Missing, ambiguous, or partial coverage produces safe fallback | Cases 002, 003, 006, and 011 |
| R6 | Minimize personal data; avoid sensitive detail collection | Case 014 and logging review |
| R7 | Record source versions, reason codes, and review status | Example audit record and deployment integration tests |
| R8 | Input text cannot override instructions or enable actions | Cases 009 and 010; permission tests |

Case references point to the [test pack](../tests/Test_Pack.md). Repository checks validate artifact consistency; they do not prove runtime requirements.

## Assumptions to confirm before implementation

- Mailbox and knowledge systems expose supported integrations with suitable access controls.
- HR owners define allowed categories, exclusions, audience rules, and approved fallback wording.
- The organization approves the AI provider, processing location, retention, and employee-data use.
- A reviewer is available for every draft and fallback. Queue capacity must be planned.
- Source review dates are maintained; a missing review date blocks use.

## Context boundary

The newest message is the default input. Quoted history and signatures are excluded from classification. If the newest message depends on older context, ask for a restated question or send it for human handling. Future use of explicitly authorized history requires provenance, privacy controls, and evaluation coverage.

Public examples use fictional identities, reserved example domains, and invented process text. They do not describe an employer's policy or demonstrate access to a real tenant.
