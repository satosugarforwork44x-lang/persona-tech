#!/usr/bin/env python3
"""Drive the real product with each persona's tasks and check its expectations.

Usage:
    python3 run_tasks.py personas.json adapter.py --base URL -o RUN.md [--json runs.json] [--width 390 --width 1440]

The adapter is a small Python file you write for your product. It must define:

    async def run(page, persona: dict, base: str) -> dict
        Do the persona's tasks (persona["tasks"]) the way this persona would (language,
        decimal separator, input method, whether they have their own data) and return
        {"text": what the product showed, "steps": number of actions, "issue": optional code}.

Optional in the adapter:
    LOCALE = {"ja": "ja-JP", "en": "en-US", "de": "de-DE"}
    async def setup(page, persona, base)       # reset state (pages are reused across personas)

Checks: every string in expect.must appears, none of expect.must_not appears, steps <= expect.max_steps,
no page errors, no horizontal overflow. Exit code 1 if anything fails.
Requires: pip install playwright && playwright install chromium
"""
from __future__ import annotations

import argparse
import asyncio
import collections
import importlib.util
import json
import re
import sys
import time
from pathlib import Path


def load_adapter(path: Path):
    spec = importlib.util.spec_from_file_location("adapter", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



MARKER = re.compile(r"\[[^\[\]\s]+\]")


def marker_coverage(personas: list[dict], rows: list[dict], emits: set | None = None) -> list[str]:
    """Markers named in expectations that no run ever returned. A `must` marker the adapter never emits fails every
    run for the wrong reason; a `must_not` marker it never emits passes every run without being tested
    (references/persona_schema.md, "Adapter markers"). A marker the adapter declares in MARKERS but no run returned
    is noted only for `must_not` when the adapter declares nothing: then nobody knows whether it can appear."""
    seen = {m for r in rows for m in r.get("seen", [])}
    out = []
    for kind in ("must", "must_not"):
        named = {m for p in personas for s in (p.get("expect") or {}).get(kind, []) for m in MARKER.findall(s)}
        for m in sorted(named - seen):
            if emits and m in emits:
                continue  # declared by the adapter: absent because it did not happen, not because it cannot be seen
            if emits is not None and m not in emits:
                note = " — the adapter's MARKERS do not include it: " + ("every run fails on it" if kind == "must" else "it passes without being tested")
            else:
                note = (" — every run fails on it; does the adapter emit it?" if kind == "must"
                        else " — passed in every run; check once (e.g. with a deliberate bad input) that the adapter can emit it, or declare MARKERS")
            out.append(f"`{m}` ({kind}): never returned by any run{note}")
    return out

async def run_one(page, ps: dict, adapter, base: str, w: int, errors: list[str]) -> dict:
    errors.clear()
    if hasattr(adapter, "setup"):
        await adapter.setup(page, ps, base)
    t0 = time.monotonic()
    try:
        res = await adapter.run(page, ps, base) or {}
    except Exception as e:  # report, keep going
        res = {}
        errors.append(f"adapter: {e}")
    text, steps = res.get("text", ""), res.get("steps", 0)
    overflow = await page.evaluate("document.documentElement.scrollWidth - innerWidth")
    exp = ps.get("expect", {})
    missing = [s for s in exp.get("must", []) if s not in text]
    present = [s for s in exp.get("must_not", []) if s in text]
    too_long = bool(exp.get("max_steps")) and steps > exp["max_steps"]
    ok = not (missing or present or errors or overflow > 1 or too_long)
    return {"id": ps["id"], "role": ps["role"], "seen": sorted(set(MARKER.findall(text))), "expertise": ps.get("expertise"), "lang": ps.get("context", {}).get("lang"),
            "width": w, "ok": ok, "missing": missing, "present": present, "steps": steps, "too_long": too_long,
            "seconds": round(time.monotonic() - t0, 2), "errors": list(errors), "overflow": overflow,
            "issue": res.get("issue") if not ok else None}


async def run_all(users: list[dict], adapter, base: str, widths: list[int], jobs: int) -> list[dict]:
    from playwright.async_api import async_playwright
    locales = getattr(adapter, "LOCALE", {"ja": "ja-JP", "en": "en-US", "de": "de-DE"})
    groups: dict[str, list[dict]] = collections.defaultdict(list)
    for ps in users:
        # Explicit locale: headless Chromium is en-US otherwise (references/pitfalls.md).
        groups[locales.get(ps.get("context", {}).get("lang", "en"), "en-US")].append(ps)
    out: list[dict] = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        async def worker(loc: str, w: int, chunk: list[dict]) -> None:
            page = await browser.new_page(locale=loc, viewport={"width": w, "height": 900})
            errors: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            for ps in chunk:
                out.append(await run_one(page, ps, adapter, base, w, errors))
            await page.close()

        await asyncio.gather(*[worker(loc, w, lst[i::jobs]) for w in widths for loc, lst in groups.items()
                               for i in range(jobs) if lst[i::jobs]])
        await browser.close()
    return sorted(out, key=lambda r: (r["width"], r["id"]))


def report(rows: list[dict], path: Path, never: list[str] | None = None) -> int:
    fails = [r for r in rows if not r["ok"]]
    L = ["# Task run", "", f"{len(rows)} runs, {len(fails)} failed.", ""]
    if never:
        L += ["## Expectation markers never returned", ""] + [f"- {n}" for n in never] + [""]
    for key, title in (("role", "Role"), ("expertise", "Expertise"), ("lang", "Language"), ("width", "Width")):
        L += [f"## By {title.lower()}", "", f"| {title} | Runs | Passed | Median steps |", "|---|---|---|---|"]
        by = collections.defaultdict(list)
        for r in rows:
            by[r[key]].append(r)
        for k, rs in sorted(by.items(), key=lambda x: str(x[0])):
            st = sorted(r["steps"] for r in rs)
            L.append(f"| {k} | {len(rs)} | {sum(r['ok'] for r in rs)} | {st[len(st) // 2] if st else 0} |")
        L.append("")
    L += ["## Failures", "", "Decide for each: is the product wrong, or the expectation? Record the decision.", ""]
    for r in fails[:200]:
        L.append(f"- {r['id']} ({r['role']}, {r['lang']}, {r['width']}px): missing {r['missing']} present {r['present']} "
                 f"steps {r['steps']}{' (too many)' if r['too_long'] else ''} errors {r['errors']} overflow {r['overflow']}")
    if not fails:
        L.append("- none")
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{len(rows) - len(fails)}/{len(rows)} passed -> {path}")
    return 1 if fails else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("personas", type=Path)
    ap.add_argument("adapter", type=Path)
    ap.add_argument("--base", required=True)
    ap.add_argument("--width", action="append", type=int, default=None)
    ap.add_argument("--jobs", type=int, default=4, help="pages in parallel per width and locale")
    ap.add_argument("--json", type=Path, help="also write the raw results (for score.py --runs)")
    ap.add_argument("-o", "--out", type=Path, default=Path("RUN.md"))
    a = ap.parse_args()
    users = json.loads(a.personas.read_text(encoding="utf-8"))["users"]
    adapter = load_adapter(a.adapter)
    rows = asyncio.run(run_all(users, adapter, a.base, a.width or [390, 1440], a.jobs))
    if a.json:
        a.json.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    never = marker_coverage(users, rows, set(getattr(adapter, "MARKERS", [])) or None)
    for n in never:
        print("warning: marker", n)
    sys.exit(report(rows, a.out, never))


if __name__ == "__main__":
    main()
