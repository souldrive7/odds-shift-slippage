# Builds two pages from out/*.md:
#   out/audit_artifact_stage1.html            full standalone document (internal, local viewing)
#   out/stage1_audit_artifact_page.html       the same content as an Artifact page (fragment: no doctype/html/head/body)
# Both are INTERNAL: they contain local paths and unpublished planning. The artifact page is private by default; never share it.
import io, os, re, json, base64, html, glob, datetime, sys
ROOT = r"C:/dev/capsel_run_2026-09-24/fable_stage1"
OUT = os.path.join(ROOT, "out")
os.chdir(ROOT)

def rd(p):
    return io.open(p, encoding="utf-8").read()

def md_inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    return s

def md_to_html(text):
    lines = text.splitlines()
    out = []; i = 0; n = len(lines)
    in_code = False; code = []
    para = []; lst = None; table = None
    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + md_inline(" ".join(para)) + "</p>"); para = []
    def flush_list():
        nonlocal lst
        if lst:
            tag, items = lst
            out.append(f"<{tag}>" + "".join(f"<li>{md_inline(it)}</li>" for it in items) + f"</{tag}>"); lst = None
    def flush_table():
        nonlocal table
        if table:
            hdr, rows = table
            h = '<div class="tw"><table><thead><tr>' + "".join(f"<th>{md_inline(c)}</th>" for c in hdr) + "</tr></thead><tbody>"
            for r in rows:
                h += "<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in r) + "</tr>"
            out.append(h + "</tbody></table></div>"); table = None
    while i < n:
        ln = lines[i]
        if ln.strip().startswith("```"):
            flush_para(); flush_list(); flush_table()
            if in_code:
                out.append("<pre>" + html.escape("\n".join(code)) + "</pre>"); code = []; in_code = False
            else:
                in_code = True
            i += 1; continue
        if in_code:
            code.append(ln); i += 1; continue
        if ln.startswith("|") and ln.rstrip().endswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if table is None:
                flush_para(); flush_list()
                table = (cells, [])
                if i + 1 < n and re.match(r"^\|?\s*:?-{2,}", lines[i + 1]):
                    i += 2; continue
                i += 1; continue
            else:
                table[1].append(cells); i += 1; continue
        else:
            flush_table()
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m:
            flush_para(); flush_list()
            lvl = min(len(m.group(1)) + 1, 6)  # file title is h1; shift markdown levels down one
            out.append(f"<h{lvl}>{md_inline(m.group(2))}</h{lvl}>"); i += 1; continue
        m = re.match(r"^\s*[-*]\s+(.*)$", ln)
        if m:
            flush_para()
            if lst is None or lst[0] != "ul": flush_list(); lst = ("ul", [])
            lst[1].append(m.group(1)); i += 1; continue
        m = re.match(r"^\s*\d+[.)]\s+(.*)$", ln)
        if m:
            flush_para()
            if lst is None or lst[0] != "ol": flush_list(); lst = ("ol", [])
            lst[1].append(m.group(1)); i += 1; continue
        if ln.strip() == "---":
            flush_para(); flush_list(); out.append("<hr>"); i += 1; continue
        if ln.strip() == "":
            flush_para(); flush_list(); i += 1; continue
        para.append(ln.strip()); i += 1
    flush_para(); flush_list(); flush_table()
    if in_code: out.append("<pre>" + html.escape("\n".join(code)) + "</pre>")
    return "\n".join(out)

sections = []
for p in sorted(glob.glob(os.path.join(OUT, "*.md"))):
    name = os.path.basename(p)
    sid = "s-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    sections.append((sid, name, md_to_html(rd(p))))

bil = ""
try:
    d = json.load(io.open(os.path.join("../briefing_2026-09-26/units_1.json"), encoding="utf-8"))
    rows = []
    for u in d["units"][:6]:
        for s in u.get("sentences", [])[:4]:
            rows.append((u["id"], s.get("en", ""), s.get("ja", "")))
    bil = '<div class="tw"><table><thead><tr><th>unit</th><th>English (submitted text)</th><th>日本語（対訳）</th></tr></thead><tbody>' + \
          "".join(f"<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>" for a, b, c in rows) + "</tbody></table></div>"
except Exception as e:
    bil = f"<p>(bilingual sample unavailable: {html.escape(str(e))})</p>"

img = ""
mp = os.path.join(ROOT, "agents/w1_11_figures/mock_fig1_C.png")
if os.path.exists(mp):
    b64 = base64.b64encode(open(mp, "rb").read()).decode()
    img = f'<figure><img src="data:image/png;base64,{b64}" alt="Mock of the recommended Fig. 1 design C, drawn from synthetic numbers"><figcaption>Recommended Fig. 1 design C (MOCK, synthetic numbers; agents/w1_11_figures/mock_fig1_C.png).</figcaption></figure>'

jsons = ""
for j in ["03_ASSET_MANIFEST.json", "07_CLAIM_EVIDENCE_MATRIX.json"]:
    jp = os.path.join(OUT, j)
    if os.path.exists(jp):
        jsons += f"<details><summary>{j}</summary><pre>{html.escape(rd(jp)[:400000])}</pre></details>"

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
toc = "".join(f'<li><a href="#{sid}">{html.escape(name)}</a></li>' for sid, name, _ in sections)
toc += '<li><a href="#bilingual">Bilingual correspondence (spec and sample)</a></li><li><a href="#json">Machine-readable manifests</a></li>'
body = "".join(f'<section id="{sid}"><h1 class="file">{html.escape(name)}</h1>{h}</section>' for sid, name, h in sections)
tail = f"""<section id="bilingual"><h1 class="file">Bilingual correspondence (specification for Stage 2, with a sample)</h1>
<p>Stage 2's internal HTML pairs every submitted English paragraph with its Japanese rendering at paragraph level, keyed by unit ID, with the evidence tier and the registration anchor of each paragraph. The sample below comes from the existing sentence guide of draft 13 (briefing_2026-09-26/units_1.json); the new draft will be paired the same way, generated from the LaTeX source by unit.</p>
{bil}
{img}
</section>
<section id="json"><h1 class="file">Machine-readable manifests</h1>{jsons}</section>"""

CSS = """
:root{--bg:#FAFAF7;--fg:#1F2328;--muted:#5C6370;--line:#D9DCD6;--acc:#1F5F8B;--code:#EFF1EC;--warn-bg:#FBF3DC;--warn-fg:#5A4300;--warn-line:#E7D28A}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#14171A;--fg:#E6E8E3;--muted:#9AA3AD;--line:#2C3238;--acc:#7FB3DE;--code:#1D2126;--warn-bg:#3A3110;--warn-fg:#F0DFA0;--warn-line:#6A5A20;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#14171A;--fg:#E6E8E3;--muted:#9AA3AD;--line:#2C3238;--acc:#7FB3DE;--code:#1D2126;--warn-bg:#3A3110;--warn-fg:#F0DFA0;--warn-line:#6A5A20;color-scheme:dark}
body{margin:0;background:var(--bg);color:var(--fg);font-family:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:15px;line-height:1.55}
.wrap{max-width:1100px;margin:0 auto;padding-block:0 48px;padding-inline:16px}
header.top{position:sticky;top:env(safe-area-inset-top,0px);background:var(--bg);border-bottom:1px solid var(--line);padding-block:10px;z-index:5;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:baseline}
header.top .name{font-family:"Source Serif 4",Georgia,serif;font-size:22px;font-weight:600;margin:0}
header.top .meta{color:var(--muted);font-size:13px}
header.top select{font:inherit;font-size:13px;color:var(--fg);background:var(--code);border:1px solid var(--line);border-radius:4px;padding:4px 6px;max-width:100%}
.warn{background:var(--warn-bg);color:var(--warn-fg);border:1px solid var(--warn-line);padding:10px 14px;margin-block:16px;border-radius:4px}
nav.toc{columns:2;column-gap:24px;margin-block:12px 24px}
nav.toc ul{list-style:none;padding:0;margin:0}
nav.toc li{margin:3px 0;break-inside:avoid;font-size:14px}
a{color:var(--acc)}
h1.file{font-family:"Source Serif 4",Georgia,serif;font-weight:600;font-size:26px;line-height:1.2;border-top:3px solid var(--acc);padding-top:14px;margin-top:48px;text-wrap:balance}
h2{font-size:21px;margin-top:28px;text-wrap:balance}
h3{font-size:17px;margin-top:22px}
h4,h5,h6{font-size:15px;margin-top:18px}
p,li{max-width:78ch}
.tw{overflow-x:auto;margin-block:10px;border:1px solid var(--line);border-radius:4px}
table{border-collapse:collapse;font-size:13px;min-width:100%}
th,td{border:1px solid var(--line);padding:5px 8px;vertical-align:top;text-align:left}
th{background:var(--code);position:sticky;top:0}
td{font-variant-numeric:tabular-nums}
pre{background:var(--code);padding:10px;overflow-x:auto;font-size:12.5px;font-family:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;border-radius:4px}
code{background:var(--code);padding:0 4px;border-radius:3px;font-family:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;font-size:0.92em}
figure{margin:16px 0}figure img{max-width:100%;height:auto;border:1px solid var(--line)}figcaption{color:var(--muted);font-size:13px}
details summary{cursor:pointer;color:var(--acc)}
hr{border:0;border-top:1px solid var(--line);margin-block:20px}
a:focus-visible,select:focus-visible,summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
@media (max-width:640px){nav.toc{columns:1}h1.file{font-size:22px}}
@media (prefers-reduced-motion: reduce){*{scroll-behavior:auto}}
"""
jump = '<label class="meta" for="jump">Jump to</label> <select id="jump" onchange="if(this.value){location.hash=this.value;this.selectedIndex=0}"><option value="">a deliverable</option>' + \
       "".join(f'<option value="{sid}">{html.escape(name)}</option>' for sid, name, _ in sections) + '</select>'

content = f"""<div class="wrap">
<header class="top"><h1 class="name">Stage 1 Audit</h1><span class="meta">ECIR 2027 redesign, built {now}. Internal: contains local paths. Private; do not share.</span>{jump}</header>
<div class="warn">Internal working document for the author and the integrator. No sealed result was used; every result-dependent statement is a conditional over the outcome scenarios S-A to S-E.</div>
<nav class="toc"><ul>{toc}</ul></nav>
{body}
{tail}
</div>"""

fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono&family=Source+Serif+4:wght@600&display=swap">'

# 1. artifact page (fragment)
art = f"<title>Stage 1 Audit</title>\n{fonts}\n<style>{CSS}</style>\n{content}\n"
io.open(os.path.join(OUT, "stage1_audit_artifact_page.html"), "w", encoding="utf-8").write(art)
# 2. full standalone document
full = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Stage 1 Audit</title>{fonts}<style>{CSS}</style></head><body>{content}</body></html>'
io.open(os.path.join(OUT, "audit_artifact_stage1.html"), "w", encoding="utf-8").write(full)
print("wrote artifact page", len(art), "and full document", len(full))
