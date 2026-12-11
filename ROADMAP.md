# Roadmap
1. Governance, portable skills and engineering standards.
2. Engineering foundation implementation and end-to-end Factory Sandbox acceptance, including CI, packages, templates, reporting, security and applicable provisioning recovery.
3. Read-only legacy discovery and target architecture/ADRs; discovery may run independently during foundation work. Obtain approval for major architecture decisions and dependency boundaries before product implementation.
4. After foundation acceptance and applicable architecture approval, develop Azesp/dbops (Azesp DbOps; not legacy AZ.DbDeploy) and Azesp TestOps (formerly API Tester) concurrently, with independent backlogs and PRs.
5. Continue optional foundation improvements in parallel without blocking either product; preserve mandatory acceptance, security, licensing and version suitability gates.
6. Further libraries and business applications, migration and deployment validation according to approved scope.
Use GitHub Issues for epics, stories and acceptance criteria. Apply the current repository visibility policy. Do not provision unapproved candidate repositories or deploy production without approval.

Both empty public product repositories were provisioned before foundation acceptance under standing owner authorization. Implementation remains gated.

## Verified provisioning milestone
- [Azesp/dbops](https://github.com/Azesp/dbops) and [Azesp/testops](https://github.com/Azesp/testops): public, empty, default branch metadata main; verified via direct repository metadata. [Factory run 48703283592](https://github.com/Azesp/azesp-governance/actions/runs/48703283592) succeeded; #63 closed. No further creation approval required. Continue read-only discovery #60/#61 and mandatory factory-sandbox#6 acceptance in parallel; no product implementation until gates pass.
