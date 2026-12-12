# Azesp governance architecture

This repository coordinates engineering across Azesp. It holds standards, plans, repository administration workflows and evidence for decisions. Product code and reusable build implementations live in their owning repositories.

## How a change reaches delivery

1. **Identify the owner.** Use the [catalogue](planning/REPOSITORY-CATALOGUE.md) to find the proposed boundary. Compare the [factory inventory](planning/approved-repositories.json) with live GitHub access. A catalogue entry alone grants no provisioning or write permission.
2. **Check dependencies.** The [execution graph](planning/goodlooks-execution-dag.json) describes prerequisites. The [issue map](planning/roadmap-issue-map.json) connects tasks to local GitHub issues. Run `python3 scripts/select-resume-tasks.py` to read the [active registry](planning/active-resume-tasks.json). Verify each candidate against live issues, open branches, review status and writer assignments before editing.
3. **Validate in the owning repository.** [DevOps](https://github.com/Azesp/devops) maintains reusable CI. [Factory sandbox](https://github.com/Azesp/factory-sandbox) exercises integration. [Templates](https://github.com/Azesp/templates) distributes reviewed defaults. A sandbox result covers the tested configuration only. Pin adoption requires separate [suitability evidence](standards/version-suitability.md).
4. **Hand back evidence.** Link the issue, exact commit, checks, outstanding decisions and next action in the PR. Follow [review and ownership rules](AGENTS.md). Reconcile the merged revision before treating a prerequisite as accepted.

## Repository knowledge

Start with the [project skill](SKILL.md) and [decision record](DECISIONS.md). Use [status](STATUS.md) for verified outcomes and the [active handover](HANDOVER.md) for the next action. Check the [milestones](MILESTONES.md) against current issues before resuming.

Run both checks from the repository root with Python 3. The first exercises the validator fixtures. The second checks the actual checkout, including required files and discovery links.

```sh
python3 scripts/validate-project-knowledge.py --test
python3 scripts/validate-project-knowledge.py .
```

These checks run offline. Reviewers must still verify that the documents reflect current decisions and that evidence applies to the proposed revision.
