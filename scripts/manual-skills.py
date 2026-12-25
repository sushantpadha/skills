import json
import sys
from pathlib import Path

codex_manual = {"research", "grilling"}
claude_manual = {"research"}
claude_hidden = {"grill-me", "teach", "to-questionnaire", "wayfinder", "wizard"}
# grill-with-docs is the one grilling skill in Claude's menu. It calls "grilling",
# so that one stays callable by the model but leaves the menu and gives up its triggers.
claude_headers = {
    "grill-with-docs": [
        "description: Interview the user to sharpen a plan, decision or idea, and record ADRs and a glossary along the way. Use when the user wants to stress-test their thinking or says 'grill'.",
    ],
    "grilling": [
        "description: Interview loop that other skills call, such as grill-with-docs. Use only when a skill names it.",
        "user-invocable: false",
    ],
}
for name in codex_manual:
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
        manifest_path = root / ".claude-plugin/plugin.json"
        manifest = json.loads(manifest_path.read_text())
        kept = [s for s in manifest["skills"] if Path(s).name not in claude_hidden]
        if kept != manifest["skills"]:
            manifest["skills"] = kept
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        for skill in manifest["skills"]:
            name = Path(skill).name
            path = root / skill / "SKILL.md"
            if name in claude_headers:
                header, body = path.read_text().split("\n---\n", 1)
                replaced = ("description:", "user-invocable:", "disable-model-invocation:")
                lines = [l for l in header.split("\n") if not l.startswith(replaced)]
                path.write_text("\n".join(lines + claude_headers[name]) + "\n---\n" + body)
                continue
            if name not in claude_manual:
                continue
            text = path.read_text()
            header, body = text.split("\n---\n", 1)
            if "disable-model-invocation: true" in header:
                continue
            if "disable-model-invocation:" in header:
                sys.exit(f"Review existing policy in {path}")
            path.write_text(header + "\ndisable-model-invocation: true\n---\n" + body)
