import re
import sys
from pathlib import Path

FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---", re.S)


def field(block, key):
    match = re.search(rf"^{key}:\s*(.*)$", block, re.M)
    return match.group(1).strip() if match else ""


def check_skill(path):
    problems = []
    match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    if not match:
        return ["no frontmatter"]
    block = match.group(1)
    name = field(block, "name")
    if not name:
        problems.append("missing name")
    elif name != path.parent.name:
        problems.append(f"name '{name}' does not match folder '{path.parent.name}'")
    if not field(block, "description"):
        problems.append("missing description")
    return problems


def main(roots):
    failed = 0
    total = 0
    for root in roots:
        for path in sorted(Path(root).rglob("SKILL.md")):
            total += 1
            problems = check_skill(path)
            if problems:
                failed += 1
                print(f"FAIL {path}: {'; '.join(problems)}")
    print(f"checked {total} skills, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["skills"]))
