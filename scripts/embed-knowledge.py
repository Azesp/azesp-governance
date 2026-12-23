"""Refresh the isolated workflow adapter after changing validator or producer."""
from pathlib import Path
import sys
import textwrap

scripts = Path(__file__).resolve().parent
workflow = scripts.parent / ".github/workflows/project-knowledge.yml"
before, rest = workflow.read_text().split("          python3 -I - <<'PY'\n", 1)
after = rest.split("          PY\n", 1)[1]
prefix, phase = before.split("<<'PHASE'\n", 1)
before = prefix + "<<'PHASE'\n" + textwrap.indent((scripts / "knowledge-phase.py").read_text(), "          ")
before += "          PHASE\n" + phase.split("          PHASE\n", 1)[1]
source = (scripts / "validate-project-knowledge.py").read_text().split("def self_test():")[0]
source += (scripts / "knowledge-report.py").read_text()
updated = before + "          python3 -I - <<'PY'\n" + textwrap.indent(source, "          ") + "          PY\n" + after
if "--check" in sys.argv:
    if updated != workflow.read_text():
        raise SystemExit("Regenerate with python3 scripts/embed-knowledge.py")
else:
    workflow.write_text(updated)
