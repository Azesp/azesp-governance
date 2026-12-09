# Engineering quality reporting

Status: proposed; enforcement requires factory-sandbox acceptance.

All new repositories must adopt centrally maintained, reviewed and SHA-pinned reusable workflows from Azesp/devops. Do not copy scanner implementations into product repositories.

## Required evidence

- .NET unit and integration test results: TRX, HTML and JSON summary.
- Coverage: Cobertura and configured coverage gate.
- Code quality: analyzer SARIF and formatting evidence.
- Security: dependency, secret and static analysis evidence.
- Supply chain: CycloneDX, SPDX and license policy result.
- Container security: applicable to container-producing repositories.
- Custom tools: versioned report contract for DbDeploy and API Tester.
- Consolidated summary: required categories, missing evidence and overall gate.

## Acceptance

Required reports must be validated, and missing or invalid evidence must fail the gate. Never suppress a failed required check to obtain a green build. Non-applicable categories require documented approval. Keep reports free of credentials, personal data and production connection details. Default artifact retention is 14 days. Use least-privilege workflow permissions. Scanner digests and license policies require review.

Validate positive and negative cases, manual entry points and cross-repository access in factory-sandbox before adopting the foundation in new product repositories. DbDeploy and API Tester creation remains gated on foundation acceptance.

Kiro steering and repository templates must reference this policy and the approved reusable workflow versions. PRs must link an issue and provide execution evidence. Consolidated PR publication must not grant untrusted pull request code write access.
