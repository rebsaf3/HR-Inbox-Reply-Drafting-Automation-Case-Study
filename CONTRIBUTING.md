# Contributing

Contributions should improve the clarity, traceability, or evaluation of this public reference design. Do not add employee records, employer policy, tenant identifiers, credentials, or private screenshots.

## Propose a change

Use the [content update form](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study/issues/new?template=content_update.yml) for design or documentation changes, or the [bug report form](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study/issues/new?template=bug_report.yml) for broken examples or checks. Small corrections can go directly to a pull request. Sensitive findings follow [SECURITY.md](SECURITY.md).

Explain the problem, affected artifacts, and expected behavior. Use fictional examples. Do not present proposed behavior as a measured result or add new HR policy claims.

## Implement and validate

1. Create a focused branch from `main`.
2. Update all affected documents, fixtures, prompt contracts, and expected outcomes together.
3. Use Python 3.12+ and run:

   ```sh
   python scripts/validate_repo.py
   python -m unittest discover -s tests -p "test_*.py"
   git diff --check
   ```

4. For behavior changes in a separate implementation, run the [behavioral test pack](tests/Test_Pack.md) and report the configuration and actual results. Static fixture checks are not a substitute.
5. Review the [public-data checklist](redaction/public_repo_redaction_checklist.md), update the [change log](governance/change_log.md), and submit the pull request template with evidence and limitations.

## Review standards

Keep claims supported, human review mandatory, and source eligibility explicit. Diagrams must agree with the workflow. Preserve a safe fallback for every uncertainty/failure path. Maintainers review changes before merge; deployment changes also need the relevant HR, privacy, and operations approvals described in [change control](governance/change_control.md).

Use UTF-8, LF newlines, descriptive links, and readable Markdown. The Python validator uses only the standard library. Avoid adding dependencies or platform-specific configuration without a clear need. Contributions are provided under the repository's [MIT license](LICENSE) and follow the [Code of Conduct](CODE_OF_CONDUCT.md).
