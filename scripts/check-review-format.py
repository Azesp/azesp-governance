"""Check the published reviewer contract offline. Never parse or approve live PRs."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = "planning/AGENT-REVIEW-PROTOCOL.md"
FIELDS = (
    "Finding ID", "Classification", "Severity", "Status", "Reviewer and context",
    "Reviewed head", "Objective", "Problem and evidence", "Impact", "Resolution",
    "Acceptance criteria", "Positive test", "Negative test", "Regression test",
    "Scope and restrictions", "Next action", "Responsible party",
)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def parse(block, template=False):
    rows = [line.partition(": ") for line in block.strip().splitlines()]
    require(tuple(row[0] for row in rows) == FIELDS, "Missing, duplicated or reordered field")
    values = {}
    for label, separator, value in rows:
        require(separator and value.strip(), label)
        require(bool(re.fullmatch("<.+>", value)) == template, label)
        values[label] = value
    if template:
        return values
    require(re.fullmatch(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", values["Finding ID"]), "ID")
    require(re.fullmatch("[0-9a-f]{40}", values["Reviewed head"]), "head")
    require(values["Classification"] in ("verified defect", "hypothesis", "optional suggestion"), "classification")
    require(values["Severity"] in ("critical", "high", "medium", "low"), "severity")
    require(values["Status"] in ("blocking", "nonblocking"), "status")
    if values["Classification"] == "optional suggestion":
        require(values["Status"] == "nonblocking", "optional finding blocks")
    for key in ("Positive test", "Negative test", "Regression test"):
        if values[key].upper().startswith("N/A"):
            require(re.fullmatch(r"N/A - .*\w.*", values[key]), "missing N/A reason")
    return values


def check(protocol, discovery):
    for path, text in discovery.items():
        require(PROTOCOL + "#actionable-findings)" in text, path)
    section = protocol.split("## Actionable findings\n", 1)[1].split("\n## ", 1)[0]
    template, example, replies = re.findall(r"```text\n(.*?)\n```", section, re.S)
    parse(template, template=True)
    parse(example)
    for term in ("Author response: <ID>", "fix SHA", "tests and results", "evidence",
                 "blockers and next actor", "Reviewer disposition: <ID>", "resolved or reopened",
                 "new full head SHA"):
        require(term in replies, term)
    for term in ("historical reviews", "#174 submission schema", "not native GitHub enforcement"):
        require(term in section, term)
    return template, example


def rejects(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("Invalid fixture accepted")


if __name__ == "__main__":
    protocol = (ROOT / PROTOCOL).read_text()
    docs = {p: (ROOT / p).read_text() for p in
            ("AGENTS.md", "SKILL.md", ".github/pull_request_template.md")}
    template, example = check(protocol, docs)
    for block in (template, example):
        for line in block.splitlines():
            rejects(check, protocol.replace(line, "", 1), docs)
    for path in docs:
        rejects(check, protocol, docs | {path: "No discovery link"})
    for label, invalid in (("Reviewed head", "1234567"), ("Impact", " "),
                           ("Status", "unknown"), ("Negative test", "N/A"),
                           ("Classification", "optional suggestion")):
        rejects(parse, re.sub("^" + label + ": .*", label + ": " + invalid, example, flags=re.M))
    parse(re.sub("^Negative test: .*", "Negative test: N/A - prose correction only", example, flags=re.M))
    rejects(check, protocol.replace("resolved or reopened", "done"), docs)
    # Older prose outside the new section does not need to be migrated.
    check("Historical finding: short legacy form\n" + protocol, docs)
    print("Review format, example, discovery links and compatibility fixtures passed.")
