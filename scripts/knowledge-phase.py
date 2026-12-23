"""Run only a named pinned validation phase. Never echo validator output."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

temp = Path(os.environ["RUNNER_TEMP"])
phase = sys.argv[1]
argument = {"fixtures": "--test", "repository": "."}[phase]
command = [sys.executable, "-I", ".knowledge-validator/scripts/validate-project-knowledge.py", argument]
log = "knowledge-validation" if phase == "repository" else "knowledge-fixtures"
with (temp / log).open("wb") as stream:
    start = time.monotonic_ns()
    utc = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT)
    end = time.monotonic_ns()
record = dict(phase=phase, start=start, end=end, startedUtc=utc,
              endedUtc=datetime.now(timezone.utc).isoformat(), exitCode=result.returncode,
              runId=os.environ["GITHUB_RUN_ID"], attempt=os.environ["GITHUB_RUN_ATTEMPT"],
              sha=os.environ["GITHUB_SHA"])
(temp / (phase + ".json")).write_text(json.dumps(record))
sys.exit(result.returncode)
