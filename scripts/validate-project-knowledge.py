"""Validate local project knowledge; no network or external dependencies."""
import argparse
import pathlib
import re
import tempfile
from urllib.parse import unquote, urlsplit

REQUIRED = ("SKILL.md", "AGENTS.md", "README.md", "ARCHITECTURE.md",
            "DECISIONS.md", "STATUS.md", "HANDOVER.md", "ROADMAP.md")


SECTIONS = ("Purpose", "End goal", "Capabilities", "Boundaries", "Discovery", "Continuation")

DIRECTORY_INDEXES = ("skills/README.md", "docs/README.md")


def validate(root, results=None):
    def record(rule, passed):
        if results is not None:
            results[rule] = passed

    errors = []
    for name in REQUIRED + DIRECTORY_INDEXES:
        path = root / name
        present = path.is_file() and bool(path.read_text(encoding="utf-8").strip())
        record("document." + name, present)
        if not present:
            errors.append(f"Missing or empty: {name}")
    agents = root / "AGENTS.md"
    if agents.is_file():
        linked = bool(re.search(r"\]\((?:\./)?SKILL\.md\)", agents.read_text(encoding="utf-8")))
        record("agents.discovery", linked)
    else:
        linked = None
    if linked is False:
        errors.append("AGENTS.md must link local SKILL.md")
    skill = root / "SKILL.md"
    if skill.is_file():
        headings = set()
        fence = None
        for line in skill.read_text(encoding="utf-8").splitlines():
            marker = re.match(r"^\s*(`{3,}|~{3,})", line)
            if marker:
                token = marker.group(1)
                if fence is None:
                    fence = token
                elif token[0] == fence[0] and len(token) >= len(fence):
                    fence = None
                continue
            if fence is None:
                match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
                if match:
                    headings.add(match.group(1).casefold())
        for section in SECTIONS:
            record("skill." + section, section.casefold() in headings)
            if section.casefold() not in headings:
                errors.append("Missing SKILL section: " + section)
    # Inline relative links in required documents; external URLs and
    # fragment-only references are deliberately outside this offline check.
    for name in REQUIRED + DIRECTORY_INDEXES:
        path = root / name
        if not path.is_file():
            continue
        valid_links = True
        fenced = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if re.match(r"^\s*(?:\x60{3,}|~{3,})", line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in re.finditer(r"\]\((<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)", line):
                target = match.group(1).strip("<>")
                try:
                    url = urlsplit(target)
                except ValueError:
                    valid_links = False
                    errors.append(f"Invalid link in {name}: {target}")
                    continue
                if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                    continue
                destination = (path.parent / unquote(url.path)).resolve()
                if root.resolve() not in (destination, *destination.parents) or not destination.exists():
                    valid_links = False
                    errors.append(f"Broken local link in {name}: {target}")
        record("links." + name, valid_links)
    return errors


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        for name in REQUIRED + DIRECTORY_INDEXES:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text("# Fixture\n", encoding="utf-8")
        (root / "AGENTS.md").write_text("[Skill](SKILL.md)\n", encoding="utf-8")
        skill = root / "SKILL.md"
        good = "\n".join("# " + section + "\nFixture content" for section in SECTIONS) + "\n"
        skill.write_text(good)
        if validate(root):
            raise SystemExit("Positive fixture failed")
        for section in SECTIONS:
            skill.write_text(good.replace("# " + section, "```\n# " + section + "\n```"))
            assert "Missing SKILL section: " + section in validate(root)
        skill.write_text(good)
        index = root / "docs/README.md"
        index.write_text("[Broken](missing.md)")
        assert any("Broken local link" in e for e in validate(root))
        index.write_text("[Skill](../SKILL.md)")
        for name in REQUIRED + DIRECTORY_INDEXES:
            path = root / name
            original = path.read_text()
            path.unlink()
            if not validate(root):
                raise SystemExit(f"Missing-file fixture failed: {name}")
            path.write_text("", encoding="utf-8")
            if not validate(root):
                raise SystemExit(f"Empty-file fixture failed: {name}")
            path.write_text(original, encoding="utf-8")
        (root / "AGENTS.md").write_text("# No discovery\n", encoding="utf-8")
        if not validate(root):
            raise SystemExit("Missing discovery fixture failed")
        (root / "AGENTS.md").write_text("[Skill](SKILL.md)" + "\n", encoding="utf-8")
        skill = root / "SKILL.md"
        skill.write_text(good + "[Status](STATUS.md#status) [External](https://example.invalid/missing) [Anchor](#purpose)\n", encoding="utf-8")
        if validate(root):
            raise SystemExit("Valid local link fixture failed")
        for target in ("missing.md", "../outside.md"):
            skill.write_text(f"[Broken]({target})\n", encoding="utf-8")
            if not any("Broken local link" in error for error in validate(root)):
                raise SystemExit(f"Broken link fixture failed: {target}")
    print("Knowledge validation fixtures passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=pathlib.Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        if args.root is None:
            parser.error("root is required")
        failures = validate(args.root)
        if failures:
            raise SystemExit("\n".join(failures))
        print("Project knowledge structure passed")
