---
name: integration-testing
description: Apply Azesp integration testing practices.
---
# Integration testing
Read standards/ENGINEERING.md and applicable database/API standards.
Use xUnit and Testcontainers for real SQL Server/PostgreSQL and API integration tests. Deploy versioned schemas and synthetic seeds; isolate each test suite, test provider parity, auth failures, transaction rollback, migrations and contract compatibility. Capture logs and test reports; never use production data. Fail on test failures; avoid retries that conceal defects.
Record setup, commands, test evidence, cleanup results and blockers in the PR.
