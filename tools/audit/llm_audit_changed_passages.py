"""Round-6 reviewers on the university pod's ollama through the SSH tunnel (localhost:11434): the CHANGED passages only.

Usage: python llm_audit_r6.py <model> <out.md>
The prompt carries the sentence-level diff (r6_changed.diff), the S8 section of the supplement, the Limitations and
Conclusion paragraphs of the main text, and the macro values the changed sentences use; the remit is repeated after
the text (small-context models drop leading instructions).
"""

import json
import re
import sys
import time
import urllib.request
from pathlib import Path

SP = Path(__file__).resolve().parent
model, out = sys.argv[1], Path(sys.argv[2])
diff = (SP / "r6_changed.diff").read_text(encoding="utf-8", errors="replace")
supp = (SP / "r6_supp_all.txt").read_text(encoding="utf-8", errors="replace")
main = (SP / "r6_main_body.txt").read_text(encoding="utf-8", errors="replace")
i = supp.find("S8 Additional results")
s8 = supp[i:supp.find("S9 Proofs", i)] if i > 0 else supp[-40000:]
j = main.find("Limitations.")
lim = main[j:main.find("References", j)] if j > 0 else main[-6000:]

REMIT = """You are a skeptical reviewer of an ECIR 2027 (information retrieval) full-paper submission. Below are (A) the sentences that changed in the latest revision (lines starting with "+" are new, "-" are what they replaced), (B) the supplement section S8 that the new sentences cite, and (C) the Limitations and Conclusion paragraphs of the main text. Your task: for each new sentence that states a fact or a number, say whether it is supported by (B), whether it overstates, and whether it contradicts anything else in (B) or (C). Also judge the new title "When Weighted Odds Fail: Diagnosing and Repairing Class-Weight Slippage in One-vs-Rest Top-K Ranking" against what the text delivers. Answer as a markdown table: # | sentence (short quote) | finding | verdict (DEFECT / OVERSTATED / OK) | evidence. Then list the defects you would insist on before upload. Be concrete and brief; no praise."""

prompt = f"{REMIT}\n\n=== (A) CHANGED SENTENCES ===\n{diff}\n\n=== (B) SUPPLEMENT S8 ===\n{s8}\n\n=== (C) LIMITATIONS AND CONCLUSION ===\n{lim}\n\n=== REMINDER OF THE TASK ===\n{REMIT}"
n_chars = len(prompt)
t0 = time.time()
req = urllib.request.Request(
    "http://localhost:11434/api/chat",
    data=json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}], "stream": False,
                     "options": {"num_ctx": 32768, "temperature": 0.2}, "think": model.startswith("qwen") and False}).encode(),
    headers={"Content-Type": "application/json"},
)
r = json.load(urllib.request.urlopen(req, timeout=7200))
text = r["message"]["content"]
out.write_text(f"# {model} round 6 (changed passages)\n\nprompt chars: {n_chars}; wall: {time.time() - t0:.0f} s\n\n{text}\n", encoding="utf-8", newline="\n")
print("wrote", out, f"({time.time() - t0:.0f} s, {len(text)} chars)")
