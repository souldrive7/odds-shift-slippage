"""Rewrite a built PDF's timestamps to UTC and drop another publisher's name, in place and byte for byte.

Why: MiKTeX honours SOURCE_DATE_EPOCH but writes the date with the machine's local offset (``+09'00'``),
which is a locale hint in a double-anonymous submission. The replacement keeps the same number of bytes
(``+09'00'`` -> ``+00'00'``, ``+09:00`` -> ``+00:00`` in the XMP packet), so every cross-reference offset in
the file stays valid.

Usage:  python pin_pdf_dates.py main.pdf supplement.pdf
"""

from __future__ import annotations

import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

INFO = re.compile(rb"D:(\d{14})([+-])(\d{2})'(\d{2})'")
XMP = re.compile(rb"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})([+-])(\d{2}):(\d{2})")


def _shift(stamp: datetime, sign: bytes, hh: bytes, mm: bytes) -> datetime:
    off = timedelta(hours=int(hh), minutes=int(mm))
    return stamp - off if sign == b"+" else stamp + off


def pin(path: Path) -> int:
    data = path.read_bytes()

    def info(m: re.Match[bytes]) -> bytes:
        utc = _shift(datetime.strptime(m.group(1).decode(), "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc), m.group(2), m.group(3), m.group(4))
        return b"D:" + utc.strftime("%Y%m%d%H%M%S").encode() + b"+00'00'"

    def xmp(m: re.Match[bytes]) -> bytes:
        utc = _shift(datetime.strptime(m.group(1).decode(), "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc), m.group(2), m.group(3), m.group(4))
        return utc.strftime("%Y-%m-%dT%H:%M:%S").encode() + b"+00:00"

    new, n1 = INFO.subn(info, data)
    new, n2 = XMP.subn(xmp, new)
    # acmart writes its publisher into the XMP packet whatever the options; an LNCS submission should not
    # carry another publisher's name. The replacement keeps the byte length.
    acm = b"Association for Computing Machinery"
    n3 = new.count(acm)
    if n3:
        new = new.replace(acm, b"Anonymous".ljust(len(acm)))
    if new != data:
        assert len(new) == len(data), "the rewrite must not change the file length"
        path.write_bytes(new)
    return n1 + n2 + n3


if __name__ == "__main__":
    for arg in sys.argv[1:] or ["main.pdf", "supplement.pdf"]:
        p = Path(arg)
        print(f"[pin_pdf_dates] {p.name}: {pin(p)} timestamp(s) written as UTC")
