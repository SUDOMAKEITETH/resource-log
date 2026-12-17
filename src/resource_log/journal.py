from __future__ import annotations

import datetime as dt


class EntryError(ValueError):
    pass


def parse(lines: list[str]) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 2 or not parts[0] or not parts[1]:
            raise EntryError(f"malformed line: {raw!r}")
        out.append((parts[0], parts[1].lower()))
    return out


def summarize(entries: list[tuple[str, str]]) -> dict:
    from . import session as _session
    _session.require()
    cats = sorted({c for _, c in entries})
    return {
        "date": dt.date.today().isoformat(),
        "total": len(entries),
        "categories": len(cats),
        "note": ", ".join(cats)[:120],
    }
