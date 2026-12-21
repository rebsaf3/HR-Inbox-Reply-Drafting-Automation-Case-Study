# Design decisions

These decisions describe the published reference design. They do not claim a tested production implementation.

| ID | Decision | Rationale and tradeoff | Evidence |
| --- | --- | --- | --- |
| D01 | Separate routing from answering | A category identifies where to look; it cannot establish a policy answer | [Routing](../docs/04_Routing_Logic.md) |
| D02 | Require complete eligible source coverage | Prevents plausible partial answers; increases safe fallback volume | [Knowledge governance](../docs/03_Knowledge_Governance.md) |
| D03 | Require a human before every send | Keeps accountability explicit; requires reviewer capacity | [System design](../docs/02_System_Design.md) |
| D04 | Use newest message by default | Reduces stale context and personal data; dependent follow-ups need clarification | [Constraints](../docs/01_Context_And_Constraints.md) |
| D05 | Separate draft text from audit metadata | Prevents internal fields leaking into replies; needs durable joined records | [Audit example](../examples/sample_audit_record.json) |
| D06 | Keep examples synthetic and provider-neutral | Makes the design inspectable without tenant access; cannot establish integration performance | [Examples](../examples/README.md) |
| D07 | Distinguish static checks from AI evaluation | Prevents green CI being mistaken for model accuracy; requires a separate evaluation process | [Evaluation](../docs/06_Test_Plan_And_Results.md) |
| D08 | Treat knowledge text as data, not instructions | Approval of facts does not grant tool authority; needs enforcement outside prompts | [Guardrails](../docs/05_Safety_And_Guardrails.md) |

Record a new decision or revise the affected row when scope changes. Explain the alternatives considered, operational consequence, and new evaluation required in the pull request.
