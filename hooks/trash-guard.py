#!/usr/bin/env python3
"""PreToolUse hook: deny shell commands that delete files outside temp folders.

Reads the hook JSON on stdin and prints a deny decision, or nothing to allow.
It reads only the command line, so a script that deletes files still runs.
Claude Code and Codex use the same input and output.
"""
import json
import os
import re
import sys

TEMP = ["/tmp", "/var/tmp"]
if os.environ.get("TMPDIR", "").strip("/"):
    TEMP.append(os.environ["TMPDIR"].rstrip("/"))
# Commands that run another command, with the options that take a value.
WRAPPERS = {
    "sudo": {"-u", "-g", "-C", "-p", "-h", "-U", "-r", "-t", "-D"},
    "env": {"-u", "-C", "-S"},
    "nice": {"-n"},
    "ionice": {"-c", "-n", "-p"},
    "timeout": {"-s", "-k"},
    "stdbuf": {"-i", "-o", "-e"},
    "xargs": {"-I", "-n", "-P", "-d", "-L", "-E", "-s", "-a"},
    "rtk": set(), "command": set(), "exec": set(), "nohup": set(), "setsid": set(), "builtin": set(),
}
KEYWORDS = {"then", "do", "else", "elif", "if", "while", "until", "time", "!", "{", "}"}
ASSIGN = re.compile(r"[A-Za-z_]\w*=")


def split(text):
    """Split a shell line into simple commands, each a list of words."""
    commands, words, heredocs = [], [], []
    word, skip = None, None  # skip says the next word is a redirect target or heredoc end

    def end_word():
        nonlocal word, skip
        if word is None:
            return
        if skip == "heredoc":
            heredocs.append(word)
        elif skip is None:
            words.append(word)
        word, skip = None, None

    def end_command():
        nonlocal skip
        end_word()
        if words:
            commands.append(words.copy())
        words.clear()
        skip = None

    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\":
            if text[i + 1:i + 2] != "\n":
                word = (word or "") + text[i + 1:i + 2]
            i += 2
            continue
        if c == "'":
            j = text.find("'", i + 1)
            j = n if j < 0 else j
            word = (word or "") + text[i + 1:j]
            i = j + 1
            continue
        if c == '"':
            j, quoted = i + 1, ""
            while j < n and text[j] != '"':
                if text[j] == "\\" and text[j + 1:j + 2] in ('"', "\\", "$", "`"):
                    j += 1
                quoted += text[j]
                j += 1
            for inner in re.findall(r"\$\(([^()]*)\)|`([^`]*)`", quoted):
                commands.extend(split("".join(inner)))
            word = (word or "") + quoted
            i = j + 1
            continue
        if c == "#" and word is None:
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c in " \t\r":
            end_word()
        elif c == "\n":
            end_command()
            if heredocs:
                pos = i + 1
                for end in heredocs:
                    m = re.compile(r"^\t*" + re.escape(end) + "$", re.M).search(text, pos)
                    pos = m.end() + 1 if m else n
                heredocs.clear()
                i = pos
                continue
        elif c in "<>" or text[i:i + 2] == "&>":
            if word and word.isdigit():
                word = None
            end_word()
            m = re.compile(r"<<<|<<-?|[<>&|]+").match(text, i)
            skip = "heredoc" if m.group() in ("<<", "<<-") else "target"
            i = m.end()
            continue
        elif c in ";&|()`":
            end_command()
        else:
            word = (word or "") + c
        i += 1
    end_command()
    return commands


def unwrap(words):
    """Drop keywords, assignments and wrapper commands from the front."""
    while words:
        if words[0] in KEYWORDS or ASSIGN.match(words[0]):
            words = words[1:]
            continue
        name = os.path.basename(words[0])
        if name not in WRAPPERS:
            break
        words = words[1:]
        while words and words[0].startswith("-"):
            if name == "command" and words[0] in ("-v", "-V"):
                return []
            words = words[2:] if words[0] in WRAPPERS[name] else words[1:]
        if name == "timeout" or (name == "rtk" and words[:1] == ["proxy"]):
            words = words[1:]
    return words


def resolve(path, cwd):
    """Absolute path, or None when it depends on something we cannot know."""
    path = re.sub(r"^\$\{?TMPDIR\}?(?=/|$)", os.environ.get("TMPDIR") or "/tmp", path)
    path = os.path.expanduser(path)
    if "$" in path or (cwd is None and not path.startswith("/")):
        return None
    full = os.path.join(cwd or "/", path)
    # Deleting a symlink removes the link, so follow links in the parent folders only.
    if path.endswith("/") or os.path.basename(full) in (".", ".."):
        return os.path.realpath(full)
    return os.path.join(os.path.realpath(os.path.dirname(full)), os.path.basename(full))


def is_temp(path, cwd):
    full = resolve(path, cwd)
    return full is not None and any(full.startswith(t + "/") for t in TEMP)


def check(line, cwd):
    """Name of the first deleting command that reaches outside temp folders, or None."""
    variables = {}
    for words in split(line):
        words = [re.sub(r"\$\{?(\w+)\}?", lambda m: variables.get(m[1], m[0]), w) for w in words]
        if all(ASSIGN.match(w) for w in words):
            variables.update(w.split("=", 1) for w in words)
            continue
        words = unwrap(words)
        if not words:
            continue
        name, args = os.path.basename(words[0]), words[1:]
        if name == "cd":
            cwd = resolve(next((a for a in args if not a.startswith("-")), "~"), cwd)
        elif name in ("rm", "shred"):
            if "--help" in args or "--version" in args:
                continue
            end = args.index("--") if "--" in args else len(args)
            paths = [a for i, a in enumerate(args[:end]) if not a.startswith("-")
                     and not (name == "shred" and i and args[i - 1] in ("-n", "-s"))] + args[end + 1:]
            if not paths or not all(is_temp(p, cwd) for p in paths):
                return name
        elif name == "find":
            runs_delete = any(a in ("-exec", "-execdir", "-ok", "-okdir") and os.path.basename(b) in ("rm", "shred")
                              for a, b in zip(args, args[1:]))
            if "-delete" in args or runs_delete:
                starts = []
                for a in args:
                    if a in ("-H", "-L", "-P"):
                        continue
                    if a.startswith("-") or a in ("(", "!"):
                        break
                    starts.append(a)
                if not all(is_temp(s, cwd) for s in starts or ["."]):
                    return "find -delete"
        elif name == "git":
            repo = cwd
            while args and args[0].startswith("-"):
                if args[0] == "-C" and len(args) > 1:
                    repo = resolve(args[1], repo)
                args = args[2:] if args[0] in ("-C", "-c") else args[1:]
            dry = any(a == "--dry-run" or re.match(r"-[a-zA-Z]*n", a) for a in args[1:])
            if args[:1] == ["clean"] and not dry and not is_temp(".", repo):
                return "git clean"
        elif name in ("bash", "sh", "zsh", "dash", "eval"):
            if name == "eval":
                script = " ".join(args)
            else:
                script = next((b for a, b in zip(args, args[1:]) if re.fullmatch(r"-[a-z]*c", a)), "")
            found = check(script, cwd)
            if found:
                return found
    return None


def main():
    data = json.load(sys.stdin)
    command = (data.get("tool_input") or {}).get("command")
    if not isinstance(command, str):
        return
    found = check(command, data.get("cwd") or os.getcwd())
    if not found:
        return
    reason = (f"Blocked `{found}`: move files to system Trash instead of deleting them. "
              "Run `trash-put <paths>`. For `git clean`, list the files with `git clean -n` first. "
              "Under /mnt/data/vault, move them into _trash/ and add a line to _moves.log. "
              "Deleting inside /tmp is allowed.")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}}))


if __name__ == "__main__":
    main()
