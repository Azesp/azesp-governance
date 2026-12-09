---
name: ephemeral-infrastructure
description: Apply Azesp ephemeral infrastructure practices.
---
# Ephemeral infrastructure
Read standards/ENGINEERING.md and applicable database/API standards.
Use disposable containers with pinned supported image versions, readiness probes, isolated networks and dynamically allocated ports. Use least privilege and ephemeral credentials. Apply migrations before tests; capture diagnostics on failure and always dispose containers and volumes. Compose is suitable for multi-service scenarios. Enforce timeouts and resource budgets; no persistent cloud infrastructure without approval.
Record setup, commands, test evidence, cleanup results and blockers in the PR.
