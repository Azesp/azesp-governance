---
name: database-design
description: Design and validate Azesp relational schemas and migrations.
---
Read standards/DATABASE-STANDARDS.md and ENGINEERING.md. Identify entities, ownership, tenant boundaries, keys, constraints and access patterns. Design provider-specific migrations and synthetic seeds. Test actual deployment and constraints in temporary databases, record query plans for critical paths, migration evidence and recovery strategy. Never expose internal numeric IDs or production data.
