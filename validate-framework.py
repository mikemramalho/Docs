from pathlib import Path
import json, re, sys

root = Path(__file__).resolve().parents[1]
errors = []
required = [
    "CLAUDE.md", ".claude/settings.json", ".claude/agents/chief-architect.md",
    ".claude/skills/openspec-governance/SKILL.md",
    ".claude/commands/run-feature.md", "docs/security-model.md"
]
for item in required:
    if not (root / item).exists():
        errors.append(f"Missing required file: {item}")

try:
    settings = json.loads((root / ".claude/settings.json").read_text(encoding="utf-8"))
    deny = settings.get("permissions", {}).get("deny", [])
    for forbidden in ["Bash(gh pr merge:*)", "Bash(git push --force:*)"]:
        if forbidden not in deny:
            errors.append(f"Missing deny rule: {forbidden}")
except Exception as exc:
    errors.append(f"Invalid settings.json: {exc}")

for path in (root / ".claude/agents").glob("*.md"):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\nname:" not in text or "\ndescription:" not in text:
        errors.append(f"Invalid agent frontmatter: {path.relative_to(root)}")

for path in (root / ".claude/skills").glob("*/SKILL.md"):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\nname:" not in text or "\ndescription:" not in text:
        errors.append(f"Invalid skill frontmatter: {path.relative_to(root)}")

if errors:
    print("AISEF validation FAILED")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("AISEF validation PASSED")
