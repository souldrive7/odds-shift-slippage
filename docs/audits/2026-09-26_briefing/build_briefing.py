"""Assemble the bilingual briefing page: overview.json + units_*.json (annotators) + figures (PNG data URIs) + the
argument chain of the 09-25 reading guide -> the reading-guide artifact file (same path, same URL)."""
import base64
import json
from pathlib import Path

B = Path(__file__).parent
OUT = Path(r"C:/dev/capsel_run_2026-09-24/panel3_2026-09-25/reading_guide.html")
data = json.loads((B / "overview.json").read_text(encoding="utf-8"))

units = []
for f in sorted(B.glob("units_*.json")):
    units += json.loads(f.read_text(encoding="utf-8"))["units"]
for i, u in enumerate(units, 1):  # one numbering over the whole paper, in reading order
    u["id"] = f"U{i:02d}"
    sec = u.get("section", "")
    u["section_group"] = ("図表" if sec.startswith(("Fig", "Table")) else sec.split(" (")[0])
data["units"] = units

groups = {}
for u in units:
    g = groups.setdefault(u["section_group"], {"name": u["section_group"], "pages": set(), "units": 0, "roles": []})
    if u.get("page"):
        g["pages"].add(int(u["page"]))
    g["units"] += 1
    for s in u.get("serves", []):
        g["roles"].append(s)
JA = {"originality": "独創性", "quality": "研究の質", "significance": "貢献・意義", "relevance": "IR との関連", "clarity": "明瞭さ"}
secs = []
for g in groups.values():
    p = sorted(g["pages"])
    top = sorted(set(g["roles"]), key=lambda r: -g["roles"].count(r))[:2]
    secs.append({"name": g["name"], "pages": (f"{p[0]}–{p[-1]}" if len(p) > 1 else (str(p[0]) if p else "")), "units": g["units"],
                 "role_ja": "、".join(JA.get(r, r) for r in top)})
data["sections"] = secs

old = json.loads(Path(r"C:/dev/capsel_run_2026-09-24/panel3_2026-09-25/guide_data.json").read_text(encoding="utf-8"))
sec_of = {u["id"]: u["section"] for u in old["units"]}
data["chain"] = [{"claim_ja": c["claim_ja"] + "（" + "、".join(dict.fromkeys(sec_of.get(x, x) for x in c["units"])) + "）", "units": []} for c in old["chain"]]

figs = json.loads((B / "figures.json").read_text(encoding="utf-8")) if (B / "figures.json").exists() else []
for f in figs:
    caps = [u for u in units if u.get("section", "").startswith(f["label"]) and u.get("kind") == "caption"]
    tabs = [u for u in units if u.get("section", "").startswith(f["label"]) and u.get("kind") == "table"]
    if caps:
        c = caps[0]
        f["caption_en"] = " ".join(s.get("en", "") for s in c.get("sentences", []))
        f["caption_ja"] = " ".join(s.get("ja", "") for s in c.get("sentences", []))
        f["scores"] = dict(c.get("scores", {}))
    if tabs and tabs[0].get("scores"):
        f["scores"] = dict(tabs[0]["scores"])  # the display itself, when it is scored as a unit
        f["note_ja"] = (f.get("note_ja", "") + " " + tabs[0].get("point_ja", "")).strip()
    p = Path(f.pop("png", ""))
    if p.is_file():
        f["img"] = "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
data["figures"] = figs

payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = (B / "briefing_template.html").read_text(encoding="utf-8").replace("/*DATA*/", payload, 1)
OUT.write_text(html, encoding="utf-8")
n_s = sum(len(u.get("sentences", [])) for u in units)
print("units", len(units), "sentences", n_s, "figures", len(figs), "bytes", len(html.encode("utf-8")))
