import json, re, shutil, subprocess, sys, tempfile, pathlib
OWNER = "souldrive7"
PUBLIC_URL = "https://github.com/souldrive7/odds-shift-slippage.git"
HIGH = [r"\bECIR\b", r"ecir27", r"EasyChair"]
INFO = [r"\bGoto\b", r"Shiga", r"souldrive7", r"0009-0004"]

def run(args):
    try:
        r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="ignore")
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except FileNotFoundError:
        return 127, "command not found: " + args[0]

print("=" * 68); print("1. Repository visibility"); print("=" * 68)
rc, out = run(["gh", "repo", "list", OWNER, "--limit", "100", "--json", "name,visibility,description"])
if rc == 0:
    for r in sorted(json.loads(out), key=lambda x: x["visibility"]):
        vis = "PUBLIC " if r["visibility"] == "PUBLIC" else "private"
        desc = (r.get("description") or "")[:64]
        flag = "  <== venue named in a PUBLIC description" if r["visibility"] == "PUBLIC" and re.search(r"\bECIR\b", desc) else ""
        print("  [" + vis + "] " + r["name"] + ": " + desc + flag)
else:
    print("  gh CLI unavailable -- check https://github.com/" + OWNER + "?tab=repositories by hand")

print(); print("=" * 68); print("2. Public refs of the public repo"); print("=" * 68)
rc, out = run(["git", "ls-remote", "--heads", "--tags", PUBLIC_URL])
for line in out.splitlines():
    if not line.strip(): continue
    ref = line.split()[-1]
    print("  " + ref + ("   <== venue/anon name is PUBLIC" if re.search(r"ecir|anon", ref, re.I) else ""))

print(); print("=" * 68); print("3. Content of the public repo HEAD"); print("=" * 68)
tmp = tempfile.mkdtemp(prefix="pubaudit_")
rc, out = run(["git", "clone", "--depth", "1", "--quiet", PUBLIC_URL, tmp])
if rc != 0:
    print("  clone failed: " + out); sys.exit(1)
root = pathlib.Path(tmp)
exts = {".md",".py",".tex",".yml",".yaml",".sh",".ps1",".cff",".json",".toml",".txt",".bib"}
crit, place, high, info = [], [], [], 0
for p in root.rglob("*"):
    if not p.is_file() or ".git" in p.parts or p.suffix not in exts: continue
    try: txt = p.read_text(encoding="utf-8", errors="ignore")
    except Exception: continue
    for i, line in enumerate(txt.splitlines(), 1):
        loc = str(p.relative_to(root)) + ":" + str(i) + ": " + line.strip()[:104]
        if re.search(r"oddslip-anon|export_anonymous_mirror", line): crit.append(loc)
        elif re.search(r"anonymous\.4open\.science", line):
            (place if "XXXX" in line else crit).append(loc)
        if any(re.search(x, line) for x in HIGH): high.append(loc)
        if any(re.search(x, line) for x in INFO): info += 1
print("  CRITICAL - real anonymous-mirror identity in the public repo: " + str(len(crit)))
for h in crit[:20]: print("    " + h)
print("  placeholder 4open URL (harmless): " + str(len(place)))
print("  HIGH - venue named in the public repo: " + str(len(high)))
for h in high[:40]: print("    " + h)
print("  INFO - author-identity lines (expected, non-anonymous repo): " + str(info))
shutil.rmtree(tmp, ignore_errors=True)
