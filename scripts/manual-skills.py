import json
import sys
from pathlib import Path

names = {"research", "grilling", "wizard"}
for name in names:
    path = Path.home() / ".agents/skills" / name / "agents/openai.yaml"
    if not path.exists():
        continue
    text = path.read_text()
    if "allow_implicit_invocation: false" in text:
        continue
    if "policy:" in text:
        sys.exit(f"Review existing policy in {path}")
    path.write_text(text.rstrip() + "\npolicy:\n  allow_implicit_invocation: false\n")

registry = Path(sys.argv[1]) / "plugins/installed_plugins.json"
if registry.exists():
    plugins = json.loads(registry.read_text())["plugins"]
    for entry in plugins.get("mattpocock-skills@claude-plugins-official", []):
        if entry["scope"] != "user":
            continue
        root = Path(entry["installPath"])
        manifest = json.loads((root / ".claude-plugin/plugin.json").read_text())
        for skill in manifest["skills"]:
            if Path(skill).name not in names:
                continue
            path = root / skill / "SKILL.md"
            text = path.read_text()
            header, body = text.split("\n---\n", 1)
            if "disable-model-invocation: true" in header:
                continue
            if "disable-model-invocation:" in header:
                sys.exit(f"Review existing policy in {path}")
            path.write_text(header + "\ndisable-model-invocation: true\n---\n" + body)
