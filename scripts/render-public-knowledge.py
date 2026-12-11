"""Render public-safe knowledge in an empty local directory; never push."""
import argparse
from pathlib import Path

PURPOSES = {
    "data-access": "Provider-neutral native ADO.NET access for SQL Server and PostgreSQL.",
    "codegen": "Reusable compile-time binding, validation, generators and analyzers.",
    "forge": "External scaffolding and code generation orchestration.",
    "dbops": "Database validation, incremental deployment and drift detection.",
    "testops": "API and database testing pipelines, assertions and evidence.",
}
GOV = "https://github.com/Azesp/azesp-governance/blob/main/"


def render(root, name):
    purpose = PURPOSES[name]
    if not root.is_dir() or any(root.iterdir()):
        raise SystemExit("Destination must be an existing empty directory")
    docs = {
        "README.md": f"# Azesp {name}\n{purpose}\n",
        "AGENTS.md": f"# Agent instructions\nRead [SKILL.md](SKILL.md) and [governance]({GOV}AGENTS.md).\n",
        "SKILL.md": f"---\nname: azesp-{name}\ndescription: Continue project work from verified evidence.\n---\n# Purpose\n{purpose}\n# End goal\nDeliver the approved product scope.\n# Capabilities\nPlanned scope: {purpose}\n# Boundaries\nNo implementation before applicable approval; no secrets or unapproved production changes.\n# Continuation\nInspect live issues, PRs and exact-head CI; update status and handover.\n# Discovery\nRead [ARCHITECTURE.md](ARCHITECTURE.md), [DECISIONS.md](DECISIONS.md), [STATUS.md](STATUS.md), [HANDOVER.md](HANDOVER.md), [ROADMAP.md](ROADMAP.md) and [governance]({GOV}SKILL.md).\n",
        "ARCHITECTURE.md": f"# Architecture\n{purpose}\nDetailed contracts require applicable architecture acceptance before implementation.\n",
        "DECISIONS.md": "# Decisions\nFollow approved central governance decisions; no new architecture decision is implied by this seed.\n",
        "STATUS.md": "# Status\nLocal knowledge seed rendered. Repository initialization, CI and implementation are not verified by this file.\n",
        "HANDOVER.md": f"# Handover\nRead [governance milestones]({GOV}MILESTONES.md), verify repository state and applicable acceptance gates before selecting work.\n",
        "ROADMAP.md": f"# Roadmap\nEnd goal: {purpose}\nFollow applicable [central milestones]({GOV}MILESTONES.md).\n",
    }
    docs.update({
        "skills/README.md": "# Project skills\nAdd approved project-specific procedures here; start with [root skill](../SKILL.md).\n",
        "docs/README.md": "# Project documentation\nStart with [architecture](../ARCHITECTURE.md) and [decisions](../DECISIONS.md).\n",
    })
    docs.update({".github/workflows/project-knowledge.yml":"name: Project knowledge\non: [push, pull_request]\npermissions:\n  contents: read\njobs:\n  validate:\n    uses: Azesp/azesp-governance/.github/workflows/project-knowledge.yml@34d3ce625e744d21c5b2891728e1aa80dac1768b\n  consolidate:\n    if: always()\n    needs: validate\n    uses: Azesp/devops/.github/workflows/consolidated-report.yml@9985a028e175469cb470a7a9d2e557fefdd6c28c\n    with:\n      expected-categories: knowledge\n      artifact-pattern: quality-report-*-${{ github.run_attempt }}\n",".github/workflows/publish-quality.yml":"name: Publish engineering quality\non:\n  workflow_run:\n    workflows: [Project knowledge]\n    types: [completed]\npermissions:\n  contents: read\n  actions: read\n  pull-requests: write\njobs:\n  publish:\n    uses: Azesp/devops/.github/workflows/publish-quality-comment.yml@9985a028e175469cb470a7a9d2e557fefdd6c28c\n    with:\n      source-workflow: Project knowledge\n      source-workflow-path: .github/workflows/project-knowledge.yml\n      expected-categories: knowledge\n"})
    for name, content in docs.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        with (root / name).open("x", encoding="utf-8") as stream:
            stream.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name", choices=sorted(PURPOSES))
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    render(args.root, args.name)
