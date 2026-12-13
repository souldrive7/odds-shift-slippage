"""Crops of the Table 3 float (caption to the last table line) and of Fig. 3 from the fit PDFs, at 200 dpi, for the
report: png/crops/<variant>_<case>_table3.png and ..._fig3.png. HYPOTHETICAL mock values only."""
from pathlib import Path

import pymupdf

HERE = Path("C:/dev/capsel_run_2026-09-24/table3_2026-09-25")
OUT = HERE / "png" / "crops"
OUT.mkdir(parents=True, exist_ok=True)


def float_box(page, head: str) -> pymupdf.Rect | None:
    hits = page.search_for(head)
    if not hits:
        return None
    top = hits[0].y0 - 4
    body_y = None
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            spans = [sp for sp in ln["spans"] if sp["text"].strip()]
            if not spans or ln["bbox"][1] <= top + 30:
                continue
            if max(sp["size"] for sp in spans) > 9.9:  # body text is 10 pt; captions 9 pt, tables 8 pt or less
                body_y = ln["bbox"][1] if body_y is None else min(body_y, ln["bbox"][1])
    bottom = (body_y - 2) if body_y else page.rect.height - 60
    return pymupdf.Rect(80, top, page.rect.width - 80, bottom)


def main() -> None:
    for pdf in sorted((HERE / "pdf").glob("*_v6_*.pdf")):
        v, case = pdf.stem.split("_", 1)
        doc = pymupdf.open(pdf)
        for head, tag in (("Table 3.", "table3"), ("Fig. 3.", "fig3")):
            for page in doc:
                if page.number >= 12:
                    break
                if head == "Fig. 3." and not page.search_for("Fig. 3."):
                    continue
                if head == "Table 3." and not page.search_for("Table 3."):
                    continue
                r = float_box(page, head)
                if head == "Fig. 3.":  # the figure sits above its caption: from the page's top margin to the caption's end
                    cap = page.search_for("Fig. 3.")[0]
                    r = pymupdf.Rect(80, 95, page.rect.width - 80, float_box(page, "Fig. 3.").y1)
                    if cap.y0 < 95:
                        continue
                page.get_pixmap(dpi=200, clip=r).save(OUT / f"{v}_{case}_{tag}.png")
                break
        doc.close()
    print("\n".join(sorted(str(p) for p in OUT.glob("*.png"))))


if __name__ == "__main__":
    main()
