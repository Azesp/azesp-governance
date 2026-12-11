"""Render public-safe knowledge in an empty local directory; never push."""
import argparse
import json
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
    catalogue = json.loads((Path(__file__).resolve().parents[1] / "planning/provisioning.json").read_text())
    approved = json.loads((Path(__file__).resolve().parents[1] / "planning/approved-repositories.json").read_text())
    if not any(e.get("name") == name and e.get("visibility") == "public" for e in approved):
        raise SystemExit("Public repository not approved")
    purpose = PURPOSES.get(name) or next((e["description"] for e in catalogue if e["name"] == name and e.get("visibility") == "public"), None)
    if not purpose:
        raise SystemExit("Missing approved public project purpose")
    if not root.is_dir() or any(root.iterdir()):
        raise SystemExit("Destination must be an existing empty directory")
    docs = {
        "README.md": f"# Azesp {name}\n{purpose}\n",
        "AGENTS.md": f"# Agent instructions\nRead [SKILL.md](SKILL.md) and [governance]({GOV}AGENTS.md). Codex delivers cohesive PRs and stops for owner review; no automatic approval or merge.\n",
        "SKILL.md": f"---\nname: azesp-{name}\ndescription: Continue project work from verified evidence.\n---\n# Purpose\n{purpose}\n# End goal\nDeliver the approved product scope.\n# Capabilities\nPlanned scope: {purpose}\n# Boundaries\nNo implementation before applicable approval; no secrets or unapproved production changes. Codex must not approve or merge PRs.\n# Continuation\nInspect live issues, PRs and exact-head CI; update status and handover.\n# Discovery\nRead [ARCHITECTURE.md](ARCHITECTURE.md), [DECISIONS.md](DECISIONS.md), [STATUS.md](STATUS.md), [HANDOVER.md](HANDOVER.md), [ROADMAP.md](ROADMAP.md) and [governance]({GOV}SKILL.md).\n",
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
    manifest = json.loads((Path(__file__).resolve().parents[1] / "planning/public-product-capabilities.json").read_text())
    if set(docs) != set(manifest["requiredFiles"]):
        raise SystemExit("Knowledge seed differs from capability manifest")
    docs.update(manifest["workflows"])
    for name, content in docs.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        with (root / name).open("x", encoding="utf-8") as stream:
            stream.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name", type=str)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    render(args.root, args.name)
