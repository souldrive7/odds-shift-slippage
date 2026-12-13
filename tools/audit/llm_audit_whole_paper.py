"""Round-5 reviewers on the university pod's ollama through the SSH tunnel (localhost:11434), native
/api/chat so that the context window can be set.

Usage: python llm_audit.py <model> <remit: ir|theory> <out.md> [--short]
  --short : supplement reduced to S8 (new results) and S9 (proofs); the remit is repeated after the text
            (for models whose context is 40k tokens, which otherwise drop the instructions)
"""

import json
import sys
import time
import urllib.request
from pathlib import Path

SP = Path(__file__).resolve().parent
model, remit, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
short = "--short" in sys.argv
body = (SP / "r5_main_body.txt").read_text(encoding="utf-8", errors="replace")
supp = (SP / "r5_supp_all.txt").read_text(encoding="utf-8", errors="replace")
if short:
    i = supp.find("S8 Additional results")
    supp = supp[i:] if i > 0 else supp[-60000:]

REMITS = {
    "ir": (
        "You are a senior ECIR reviewer (recommender systems and calibration). Read the submission as the program "
        "committee sees it: a 12-page LNCS body (references omitted) plus its online supplement. Write a REVIEW, not "
        "a summary: (1) the claims in three sentences; (2) a Markdown table of concrete problems, columns: # | "
        "severity (major/minor) | where (quote 5-15 words) | the claim | why it is a problem | minimal fix; (3) "
        "exactly one line 'Strongest reject reason:' and one line 'Minimum change to erase it:'; (4) a score on the "
        "ECIR scale (strong reject / reject / weak reject / borderline / weak accept / accept / strong accept) with one "
        "sentence. Only report what the text supports; quote exactly; do not invent numbers; do not ask for "
        "experiments that the supplement already contains."
    ),
    "theory": (
        "You are a reviewer with a statistics and learning-theory background. Write a REVIEW, not a summary. Check: "
        "every proposition, lemma, corollary and remark against its proof in section S9 (is any statement stronger "
        "than what is proved?); every number quoted in the body against the supplement's tables (report any "
        "inconsistency); every interval statement (is the paired bootstrap described correctly; are 'within' "
        "statements bounds?); the definitions (is every symbol defined before use?). Output a Markdown table: # | "
        "severity | where (quote 5-15 words) | the claim | what contradicts or weakens it (quote) | minimal fix; then "
        "exactly one line 'Strongest reject reason:' and one line 'Minimum change to erase it:'. Quote exactly; do "
        "not invent."
    ),
}
task = REMITS[remit]
user = "=== MAIN TEXT (12 body pages) ===\n" + body + "\n\n=== ONLINE SUPPLEMENT" + (" (S8 and S9 only)" if short else "") + " ===\n" + supp
if short:
    user += "\n\n=== YOUR TASK (repeated) ===\n" + task
payload = {
    "model": model,
    "messages": [{"role": "system", "content": task}, {"role": "user", "content": user}],
    "stream": False,
    "options": {"temperature": 0.2, "num_ctx": 40960 if short else 49152, "num_predict": 6000},
    "keep_alive": "2m",
}
t0 = time.time()
req = urllib.request.Request("http://localhost:11434/api/chat", data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=5400) as r:
    resp = json.loads(r.read().decode("utf-8"))
text = resp["message"]["content"]
meta = {k: resp.get(k) for k in ("prompt_eval_count", "eval_count", "total_duration")}
out.write_text(f"# {model} / {remit} ({time.time() - t0:.0f} s; {meta}; short={short})\n\n{text}\n", encoding="utf-8", newline="\n")
print("wrote", out, f"{time.time() - t0:.0f}s", meta)
