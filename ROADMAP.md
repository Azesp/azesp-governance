# Roadmap
1. Governance, portable skills and engineering standards.
2. Engineering foundation implementation and end-to-end Factory Sandbox acceptance, including CI, packages, templates, reporting, security and applicable provisioning recovery.
3. Read-only legacy discovery and target architecture/ADRs; discovery may run independently during foundation work. Obtain approval for major architecture decisions and dependency boundaries before product implementation.
4. After foundation acceptance and applicable architecture approval, provision and develop new Azesp/dbops (Azesp DbOps; not legacy AZ.DbDeploy) and Azesp TestOps (formerly API Tester) concurrently, with independent backlogs and PRs.
5. Continue optional foundation improvements in parallel without blocking either product; preserve mandatory acceptance, security, licensing and version suitability gates.
6. Further libraries and business applications, migration and deployment validation according to approved scope.
Use GitHub Issues for epics, stories and acceptance criteria. Apply the current repository visibility policy. Do not provision unapproved candidate repositories or deploy production without approval.

Exception: user approved empty public `Azesp/dbops` repository provisioning before foundation acceptance; implementation remains gated. See repository catalogue. No other repository visibility changes.
