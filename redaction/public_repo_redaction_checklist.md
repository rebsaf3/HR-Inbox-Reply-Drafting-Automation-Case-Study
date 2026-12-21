# Public repository data checklist

Run this checklist before sharing a change. Synthetic test content is preferred over redacted production material because context can still identify people or systems.

- [ ] Examples contain only invented people, requests, IDs, and process text.
- [ ] Email and demonstration links use reserved example domains, not real employee addresses or tenant links.
- [ ] No tenant IDs, connector credentials, connection references, access tokens, private keys, internal hostnames, or private share links are present.
- [ ] No employee identifiers, medical details, bank data, complaints, or investigation evidence are included.
- [ ] Screenshots, image metadata, attachments, filenames, commit messages, and workflow output have been reviewed.
- [ ] Sample policies are explicitly fictional; none imply an employer's rules or legal advice.
- [ ] Claims about deployments, approvals, accuracy, or time savings have evidence and permission to publish.
- [ ] Public GitHub author/project links and actual repository review dates are distinguished from private operational data; those public references need not be anonymized.
- [ ] The complete diff, including deleted lines, is safe to publish; removing a current file does not erase prior history.
- [ ] Local validation and tests pass. Their scope is consistency checking, not comprehensive secret detection.

If sensitive information is discovered, stop sharing it and follow [SECURITY.md](../SECURITY.md). Do not paste it into an issue to report the problem.
