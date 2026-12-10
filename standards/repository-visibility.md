# Repository visibility policy

New Azesp repositories default to public unless the owner explicitly requests private visibility or confidentiality, licensing, contractual or security requirements prohibit publication.

Before creation, confirm intended contents are suitable for public release. Never commit credentials, confidential business logic, personal data or sensitive fixtures. Use synthetic data and managed secrets. Review source, history and generated artifacts before changing existing visibility.

Use main, issue-first development, pull requests, required quality checks and branch protection where supported. Use standard hosted runners where appropriate. Do not grant write credentials to untrusted pull request code.

The owner may later change visibility to private; this cannot retract copies already obtained by others. Do not change existing repository visibility automatically.

Provisioning templates and agents must apply this default with an explicit private override. DbDeploy and API Tester remain subject to engineering foundation acceptance before creation.
