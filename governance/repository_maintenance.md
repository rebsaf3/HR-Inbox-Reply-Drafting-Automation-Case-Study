# Repository maintenance

## Review cadence

Review links, examples, scope/status statements, and related-work references quarterly and whenever behavior changes. Keep actual review dates in [change history](change_log.md). Do not advance dates without doing the review. Re-run validation after updating fixtures or documentation.

## GitHub configuration

The repository includes contribution forms, a pull request template, and a read-only validation workflow. These files take effect when published. Server-side settings are separate from files and must be verified by a repository administrator.

| Setting | Recommended target | Verification |
| --- | --- | --- |
| Visibility and license | Public; MIT with named author | Repository settings and root license |
| About | Concise description, relevant topics | Repository landing page |
| Default branch | `main` | Settings → General |
| Branch rules | PR review and successful `Validate repository` check before merge; no force pushes | Settings → Rules after the first CI run |
| Actions | Minimum token permissions; review dependency/action updates | Settings → Actions and workflow diff |
| Secret protection | Enable available secret scanning and push protection | Settings → Code security |
| Private vulnerability reports | Enable if supported; verify report entry point | Settings → Code security and Security tab |
| Merge options | Prefer squash merges for focused contributions; delete merged branches | Settings → General |

Suggested description: `Governed AI workflow case study for HR inbox reply drafting: approved-source retrieval, safe fallbacks, human review, synthetic evaluations, and change control.`

Suggested topics: `workflow-automation`, `ai-governance`, `human-in-the-loop`, `knowledge-management`, `case-study`, `power-automate`.

These are configuration targets, not assertions that the server-side features are enabled. Use [GitHub's workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) and [secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use) when changing CI. Pin actions to full commit IDs, keep checkout credentials disabled, and use pull-request events without elevated credentials.

## Hosted settings verified on 2026-12-20

- Public visibility, `main` default branch, and issues enabled.
- About description updated and six suggested topics applied.
- Private vulnerability reporting enabled and confirmed by API readback.
- Secret scanning and secret-scanning push protection enabled.
- Classic branch protection for `main` returned `Branch not protected`. Verify organization rulesets separately, then require both `Validate repository (ubuntu-latest)` and `Validate repository (windows-latest)` after the workflow has run on GitHub.

Verify hosted CI in GitHub Actions after publication; local results do not replace a hosted run. Branch protection was not changed during the review to depend on checks that had not yet run.

## Scope of automated checks

The local validator checks supported inline relative Markdown file links, JSON contracts, example consistency, and required artifacts. It does not fetch external URLs or evaluate fragment anchors, rendered accessibility, all possible Markdown syntax, Git history, secrets, or generated AI text. Review these separately as appropriate. The test suite includes invalid-input cases so malformed public examples fail visibly.
