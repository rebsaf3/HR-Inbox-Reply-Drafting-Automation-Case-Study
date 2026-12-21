# Architecture guide

The canonical diagram source is [architecture_overview.mmd](architecture_overview.mmd); the [root README](../README.md) embeds the same Mermaid flow for GitHub readers. Update both together; repository validation checks that they match.

The flow distinguishes four boundaries:

1. **Intake:** newest-message extraction and data minimization before routing.
2. **Evidence:** audience authorization, lifecycle checks, and complete source coverage before drafting.
3. **Generation:** reply-body output with independent validation and static fallback.
4. **Action:** every output reaches an authorized human; sending is outside automation permissions.

The former PNG overview has been superseded because it did not show these gates or the mandatory review boundary. The text diagram is versionable and accompanied by this explanation. Component contracts and failure behavior are detailed in [system design](../docs/02_System_Design.md).
