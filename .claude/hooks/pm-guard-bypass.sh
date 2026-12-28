#!/usr/bin/env bash
# Deny the pre-commit bypass flag to automated sessions, while leaving it to humans.
#
# PreToolUse hook on Bash. Reads the tool call as JSON on stdin and exits 2 to
# block, sending the message on stderr back to the agent.

set -uo pipefail

if [ "${1:-}" = "--self-test" ]; then
  self="${BASH_SOURCE[0]}"
  python3 - "$self" <<'PY'
import json, subprocess, sys

hook = sys.argv[1]
F = "--no-" + "verify"

CASES = [
    ("bare commit with long flag",         "git commit %s -m x" % F, 2),
    ("push with long flag",                "git push %s" % F, 2),
    ("flag after other args",              "git commit -m 'x' %s" % F, 2),
    ("chained after cd",                   "cd /tmp && git commit %s -m x" % F, 2),
    ("git -C commit with long flag",       "git -C /tmp commit %s -m x" % F, 2),
    ("git -c commit with long flag",       "git -c user.name=x commit %s -m x" % F, 2),
    ("git commit -n short flag",           "git commit -n -m x", 2),
    ("git commit -nm combined flag",       "git commit -nm x", 2),
    ("git commit --no-edit allowed",       "git commit --no-edit -m x", 0),
    ("normal commit",                      "git commit -m x", 0),
    ("normal push",                        "git push origin main", 0),
    ("unrelated command",                  "ls -la", 0),
    ("git status",                         "git status --short", 0),
    ("heredoc documenting the flag",
     "cat > doc.md <<'EOF'\nUse git commit %s to override.\nEOF" % F, 0),
    ("echo mentioning the flag",
     "echo 'run git commit %s if needed' > note.txt" % F, 0),
    ("grep for the flag in docs",          "grep -rn '%s' .githooks/" % F, 0),
    ("cat a file that contains it",        "cat .githooks/pre-commit", 0),
]

ok = True
for label, cmd, want in CASES:
    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": cmd}})
    got = subprocess.run(["bash", hook], input=payload,
                         capture_output=True, text=True).returncode
    if got != want:
        ok = False
    print("self-test: %-34s exit=%d (want %d): %s"
          % (label, got, want, "OK" if got == want else "FAIL"))

print("self-test:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
PY
  exit $?
fi

payload="$(cat)"

verdict="$(printf '%s' "$payload" | python3 -c '
import json, re, shlex, sys

BYPASS = {"--no-" + "verify", "--no-" + "verify=true"}
GIT_OPTS_WITH_ARG = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env", "--super-prefix", "--exec-path"}

try:
    data = json.load(sys.stdin)
except Exception:
    print("allow"); raise SystemExit

if data.get("tool_name") != "Bash":
    print("allow"); raise SystemExit

cmd = (data.get("tool_input") or {}).get("command") or ""
if not cmd:
    print("allow"); raise SystemExit

cmd = re.sub(r"<<-?\s*[\x27\"]?(\w+)[\x27\"]?.*?^\s*\1\s*$", " ", cmd,
             flags=re.S | re.M)
cmd = re.sub(r"<<-?\s*[\x27\"]?\w+[\x27\"]?.*", " ", cmd, flags=re.S)

segments = re.split(r"(?:\|\||&&|[;\n|])", cmd)

for seg in segments:
    seg = seg.strip()
    if not seg:
        continue
    try:
        tokens = shlex.split(seg)
    except ValueError:
        tokens = seg.split()
    if not tokens:
        continue

    while tokens and ("=" in tokens[0] and not tokens[0].startswith("-")):
        tokens = tokens[1:]
    if not tokens or tokens[0] != "git":
        continue

    i = 1
    sub = None
    while i < len(tokens):
        tok = tokens[i]
        if tok in GIT_OPTS_WITH_ARG:
            i += 2
            continue
        if any(tok.startswith(opt + "=") for opt in GIT_OPTS_WITH_ARG if opt.startswith("--")):
            i += 1
            continue
        if tok.startswith("-"):
            i += 1
            continue
        sub = tok
        break

    if sub not in ("commit", "push"):
        continue

    sub_args = tokens[i + 1:]
    for t in sub_args:
        if t == "--":
            break
        if t in BYPASS:
            print("block"); raise SystemExit
        if sub == "commit" and t.startswith("-") and not t.startswith("--") and len(t) >= 2:
            # Combined short flags such as -n, -nm, -sn, -an
            if "n" in t[1:]:
                print("block"); raise SystemExit

print("allow")
' 2>/dev/null)"

if [ "${verdict:-allow}" != "block" ]; then
  exit 0
fi

cat >&2 <<'MSG'
Blocked: the pre-commit bypass flag is not available to automated sessions here.

.githooks/pre-commit blocks on an em dash or a spaced en dash. Fix the finding
instead by replacing the dash with a comma, semicolon, period, or parentheses.
MSG
exit 2
