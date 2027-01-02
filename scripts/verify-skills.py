"""Check installed skills against fresh client menus and upstream catalogs."""
from collections import Counter
import json
from pathlib import Path
import re
import signal
import subprocess
import sys
from urllib.request import urlopen

repo = Path(__file__).resolve().parents[1]
readme = (repo / "README.md").read_text()


def listed(section):
    table = readme.split("## " + section + "\n", 1)[1].split("\n## ", 1)[0]
    return {name for row in table.splitlines() if row.startswith("| `")
            for name in re.findall(r"`/?([a-z0-9-]+)`", row.split("|")[1])}


def claude():
    msg = {"type": "control_request", "request_id": "1", "request": {"subtype": "initialize"}}
    lines = subprocess.check_output(
        ["claude", "-p", "--no-session-persistence", "--verbose", "--input-format", "stream-json",
         "--output-format", "stream-json"], input=json.dumps(msg) + "\n", text=True, timeout=30)
    for line in lines.splitlines():
        entry = json.loads(line)
        if entry.get("type") == "control_response":
            return [c["name"] for c in entry["response"]["response"]["commands"]]
    raise ValueError("No Claude menu returned")


def menu(agy=False):
    def timeout(*_):
        raise TimeoutError("No menu returned")

    signal.signal(signal.SIGALRM, timeout)
    cmd = ["agy", "acp"] if agy else ["codex", "app-server"]
    with subprocess.Popen(cmd, stdin=-1, stdout=-1, stderr=-3, text=True) as p:
        def send(method, params, number):
            msg = {"id": number, "method": method, "params": params}
            if agy:
                msg["jsonrpc"] = "2.0"
            print(json.dumps(msg), file=p.stdin, flush=True)
            for line in p.stdout:
                reply = json.loads(line)
                if reply.get("id") == number:
                    if "error" in reply:
                        raise ValueError(reply["error"])
                    if not agy or number == 1:
                        return reply["result"]
                update = reply.get("params", {}).get("update", {})
                if agy and "availableCommands" in update:
                    return update["availableCommands"]
            raise ValueError("Client exited before returning its menu")

        signal.alarm(30)
        try:
            if agy:
                send("initialize", {"protocolVersion": 1, "clientCapabilities": {}}, 1)
                commands = send("session/new", {"cwd": str(Path.cwd()), "mcpServers": []}, 2)
                return [c["name"] for c in commands]
            send("initialize", {"clientInfo": {"name": "verify", "version": "1"}}, 1)
            print('{"method":"initialized"}', file=p.stdin, flush=True)
            data = send("skills/list", {}, 2)["data"][0]
            if data.get("errors"):
                raise ValueError(data["errors"])
            return [s["name"] for s in data["skills"] if s.get("enabled", True)]
        finally:
            signal.alarm(0)
            p.terminate()


def upstream(source, folder, expected):
    with urlopen(f"https://api.github.com/repos/{source}/git/trees/HEAD?recursive=1", timeout=15) as response:
        tree = json.load(response)
    if tree.get("truncated"):
        raise ValueError("Incomplete upstream inventory")
    names = {Path(x["path"]).parent.name for x in tree["tree"]
             if folder in "/" + x["path"] and x["path"].endswith("/SKILL.md")}
    if not names:
        raise ValueError("No upstream skills found")
    print(source, "unlisted:", ", ".join(sorted(names - expected)) or "none")
    if expected - names:
        raise ValueError("Not found upstream: " + ", ".join(sorted(expected - names)))


def check(label, names, expected):
    counts = Counter(names)
    errors = [f"{name} ({counts[name]})" for name in sorted(expected) if counts[name] != 1]
    if errors:
        raise ValueError("Expected one each: " + ", ".join(errors))
    print(label, len(expected), "found once")


mine = {p.parent.name for p in (repo / "skills").glob("*/SKILL.md")}
matt = listed("Matt Pocock's skills")
pstack = listed("pstack")
shared = mine | matt | pstack
failed = False
for label, probe in [
    ("Shared files", lambda: check("Shared files", [p.parent.name for p in
        (Path.home() / ".agents/skills").glob("*/SKILL.md") if p.is_file()], shared)),
    ("Claude", lambda: check("Claude", claude(), mine | pstack | {"mattpocock-skills:" + n for n in matt})),
    ("Codex", lambda: check("Codex", menu(), shared)),
    ("Antigravity", lambda: check("Antigravity", menu(agy=True), shared)),
    ("Matt", lambda: upstream("mattpocock/skills", "/skills/", matt)),
    ("pstack", lambda: upstream("cursor/plugins", "/pstack/", pstack)),
]:
    try:
        probe()
    except (OSError, ValueError, KeyError, IndexError, subprocess.SubprocessError) as error:
        print(label, error, file=sys.stderr)
        failed = True
sys.exit(failed)
