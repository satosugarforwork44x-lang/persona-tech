#!/usr/bin/env python3
"""Turn measured facts into issues and rank them by persona weight.

Usage:
    python3 score.py personas.json scan.json -o SCORE.md [--facts facts.json] [--spec spec.json] [--runs runs.json]

personas.json  from make_personas.py (the "users" list)
scan.json      from ux_scan.py
facts.json     optional static findings you checked by hand or by grep, e.g.
               {"K2": {"hit": true, "evidence": "only the main flow warns before closing"}}
spec.json      optional; "score": {"thresholds": {...}} overrides the defaults below
runs.json      optional; JSON written by run_tasks.py --json (task failures feed K11, K14, K18)

Standard library only. Score of an issue = sum of the weights of the personas it affects
(persona-weighted priority after Pruitt & Grudin 2003), split into use (people the product
serves or must persuade) and risk (guard personas who would exploit the issue). This is an estimate, not a measurement:
the report starts with the assumptions table and ends with the limits.
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path

THRESH = {  # assumptions (references/issues.md)
    "title_only": 3, "inputs": 15, "buttons": 20, "tabs": 6, "over_long_share": 0.10,
    "abbr": 5, "kata": 0.40, "nearly_empty_share": 0.10,
}
NAMES = {
    "K1": "Screen is empty without the user's own data", "K2": "Work is silently lost on close or reload",
    "K3": "Disabled steps or buttons give no reason", "K4": "Help only on hover",
    "K5": "Too many fields or buttons in one view", "K6": "Too many tabs or steps",
    "K7": "Verbs for the same action vary", "K8": "Terms vary or abbreviations unexplained",
    "K9": "Sentences too long", "K10": "Jargon or katakana-only part names",
    "K11": "Hand-offs between tools unclear", "K12": "Exports lose assumptions or sources",
    "K13": "Unclear how far a result can be trusted", "K14": "Long computation cannot be stopped",
    "K15": "Keyboard focus invisible", "K16": "Delete cannot be undone",
    "K17": "Layout breaks with long words or zoom", "K18": "Decimal comma rejected or misread",
    "K19": "Unclear where data goes and who can see it", "K20": "Breaks offline or in old browsers",
    "K21": "Results cannot be reproduced from what is saved", "K22": "No machine-readable export or scripted path",
    "K23": "Information only by sound or only by colour", "K24": "No mapping from the old way (tool, sheet, vendor)",
    "K25": "Critique cannot be answered from the product", "K26": "Misuse and out-of-range input not guarded",
    "K27": "Contributing back is costly or invisible",
}


def ctx(p: dict, k: str):
    return p.get("context", {}).get(k)


AFFECTS = {  # which personas an issue hurts (direction from references/expertise.md and language.md)
    "K1": lambda p: not p.get("has_data", True) or p["expertise"] == "novice" or p.get("ux_role"),
    "K2": lambda p: True,
    "K3": lambda p: p["expertise"] == "novice" or p.get("tool_familiarity", 0) < 0,
    "K4": lambda p: ctx(p, "input") in ("keyboard", "screen_reader", "touch") or ctx(p, "device") == "phone",
    "K5": lambda p: p["expertise"] == "novice" or ctx(p, "device") in ("laptop", "phone"),
    "K6": lambda p: p["expertise"] == "novice" or ctx(p, "device") in ("laptop", "phone"),
    "K7": lambda p: True,
    "K8": lambda p: p["expertise"] == "novice" or ctx(p, "l2") or ctx(p, "translate") or p.get("weight", 2) == 1,
    "K9": lambda p: ctx(p, "l2") or ctx(p, "translate") or p["expertise"] == "novice" or (ctx(p, "read_share") or 1) < 0.25,
    "K10": lambda p: (ctx(p, "lang") == "ja") and (ctx(p, "l2") or p["expertise"] == "novice"),
    "K11": lambda p: any(s in (4, 5) for s in p.get("stage", [])) and p["expertise"] != "novice",
    "K12": lambda p: p.get("motive") == "power" or p.get("weight", 2) == 1,
    "K13": lambda p: p["expertise"] == "expert" or 5 in p.get("stage", []) or p.get("motive") == "power",
    "K14": lambda p: p.get("motive") == "achievement" or (ctx(p, "patience_s") or 999) < 120,
    "K15": lambda p: ctx(p, "input") in ("keyboard", "screen_reader") or p.get("ux_role"),
    "K16": lambda p: True,
    "K17": lambda p: ctx(p, "lang") == "de" or ctx(p, "input") == "zoom200" or ctx(p, "device") == "phone",
    "K18": lambda p: ctx(p, "lang") == "de",
    "K19": lambda p: p.get("stance") == "guard" or p.get("group") in ("N", "O") or ctx(p, "network") == "offline",
    "K20": lambda p: ctx(p, "network") in ("offline", "slow") or ctx(p, "browser") == "old",
    "K21": lambda p: p["expertise"] == "expert" or p.get("group") in ("K", "L", "N", "O") or p.get("motive") == "power",
    "K22": lambda p: p.get("group") == "M",
    "K23": lambda p: ctx(p, "hearing") == "low" or ctx(p, "vision") == "cvd" or ctx(p, "input") == "screen_reader",
    "K24": lambda p: p.get("group") == "I",
    "K25": lambda p: p["expertise"] == "expert" and p.get("motive") == "power",
    "K26": lambda p: p.get("stance") == "guard" or p["expertise"] == "novice",
    "K27": lambda p: False,
}
# A persona is also affected when its roster archetype lists the code in likely_issues (examples/roster.json).
STANCE_RISK = ("guard",)   # guard personas exploit an issue: their weight is reported as risk, not as use
HALF = {"K7": lambda p: p["expertise"] == "expert", "K16": lambda p: p["expertise"] == "novice"}


def detect(scan: dict, th: dict) -> dict[str, dict]:
    rows = [(key, r) for key, s in scan["screens"].items() for r in s["rows"]]
    n = len(rows) or 1
    found: dict[str, dict] = {}

    def add(code: str, ev: str, locales: set | None = None):
        found[code] = {"evidence": ev, "locales": sorted(locales) if locales else None}

    def where(pred):
        hits = [(k, r) for k, r in rows if pred(r)]
        return hits, {k.split("|")[0] for k, _ in hits}

    hits, loc = where(lambda r: r["nearly_empty"])
    if len(hits) / n > th["nearly_empty_share"]:
        add("K1", f"{len(hits)} of {n} screens are nearly empty", loc)
    hits, loc = where(lambda r: r["disabled_no_why"] > 0)
    if hits:
        add("K3", f"{sum(r['disabled_no_why'] for _, r in hits)} disabled controls without a reason on {len(hits)} screens", loc)
    hits, loc = where(lambda r: r["title_only"] > th["title_only"])
    if hits:
        add("K4", f"hover-only help above {th['title_only']} on {len(hits)} screens (max {max(r['title_only'] for _, r in hits)})", loc)
    hits, loc = where(lambda r: r["inputs"] > th["inputs"] or r["buttons"] > th["buttons"])
    if hits:
        add("K5", f"{len(hits)} screens above {th['inputs']} inputs or {th['buttons']} buttons (max {max(r['inputs'] for _, r in hits)} inputs, {max(r['buttons'] for _, r in hits)} buttons)", loc)
    hits, loc = where(lambda r: r["tabs"] > th["tabs"])
    if hits:
        add("K6", f"{len(hits)} screens with more than {th['tabs']} tabs (max {max(r['tabs'] for _, r in hits)})", loc)
    hits, loc = where(lambda r: len(r["abbr"]) > th["abbr"])
    if hits:
        ab = sorted({a for _, r in hits for a in r["abbr"]})[:15]
        add("K8", f"{len(hits)} screens with more than {th['abbr']} unexplained abbreviations ({', '.join(ab)})", loc)
    sents = sum(r["sentences"] for _, r in rows)
    longs = sum(r["over_long"] for _, r in rows)
    if sents and longs / sents > th["over_long_share"]:
        add("K9", f"{longs} of {sents} sentences are long ({longs / sents:.0%}; limit {th['over_long_share']:.0%})",
            {k.split('|')[0] for k, r in rows if r["over_long"]})
    hits, loc = where(lambda r: (r["kata"] or 0) > th["kata"])
    if hits:
        add("K10", f"katakana share above {th['kata']} on {len(hits)} screens", loc)
    hits, loc = where(lambda r: r.get("results") and r.get("state") == "open" and r.get("badges") == 0)
    if hits:
        add("K13", f"{len(hits)} screens with results but no source / confidence note", loc)
    hits, loc = where(lambda r: r.get("focus_lost", 0) > 0)
    if hits:
        add("K15", f"{sum(r['focus_lost'] for _, r in hits)} focusable elements show no focus on {len(hits)} screens", loc)
    hits, loc = where(lambda r: r["overflow_x"] or r["clipped"])
    if hits:
        add("K17", f"overflow or clipped labels on {len(hits)} screens", loc)
    hosts = sorted({h for s in scan["screens"].values() for h in s.get("ext_hosts", [])})
    if hosts:
        add("K19", f"contacts {len(hosts)} outside hosts: {', '.join(hosts[:6])}")
        need = [h for h in hosts if any(t in h for t in ("(script)", "(stylesheet)", "(font)", "(fetch)", "(xhr)"))]
        if need:
            add("K20", f"needs outside resources to work offline: {', '.join(need[:6])}")
    hits, loc = where(lambda r: r.get("media_no_text", 0) > 0)
    if hits:
        add("K23", f"{sum(r['media_no_text'] for _, r in hits)} audio/video elements without captions on {len(hits)} screens", loc)
    if rows and "downloads" in rows[0][1] and not any(r.get("downloads", 0) for _, r in rows):
        add("K22", "no export or download control found on any measured screen")
    return found


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("personas", type=Path)
    ap.add_argument("scan", type=Path)
    ap.add_argument("--facts", type=Path)
    ap.add_argument("--spec", type=Path)
    ap.add_argument("--runs", type=Path)
    ap.add_argument("-o", "--out", type=Path, default=Path("SCORE.md"))
    a = ap.parse_args()
    users = json.loads(a.personas.read_text(encoding="utf-8"))["users"]
    scan = json.loads(a.scan.read_text(encoding="utf-8"))
    th = {**THRESH, **(json.loads(a.spec.read_text(encoding="utf-8")).get("score", {}).get("thresholds", {}) if a.spec else {})}
    found = detect(scan, th)
    checked_ok: set[str] = set()
    if a.facts:
        for code, f in json.loads(a.facts.read_text(encoding="utf-8")).items():
            if f.get("hit"):
                found[code] = {"evidence": f.get("evidence", "static check"), "locales": f.get("locales")}
            elif f.get("hit") is False:   # checked by hand: not a problem (overrides an automatic finding)
                found.pop(code, None)
                checked_ok.add(code)
    if a.runs:
        for r in json.loads(a.runs.read_text(encoding="utf-8")):
            if not r["ok"] and r.get("issue"):
                found.setdefault(r["issue"], {"evidence": "task failures in run_tasks.py", "locales": None})

    rows = []
    for code, f in found.items():
        hit = []
        for p in users:
            if f["locales"] and not any(ctx(p, "lang") == l.split("-")[0] for l in f["locales"]):
                continue
            if code in p.get("likely_issues", []) or AFFECTS.get(code, lambda p: True)(p):
                hit.append(p)
        w = lambda p: p.get("weight", 2) * (0.5 if HALF.get(code, lambda p: False)(p) else 1)
        use = sum(w(p) for p in hit if p.get("stance") not in STANCE_RISK)
        risk = sum(w(p) for p in hit if p.get("stance") in STANCE_RISK)
        rows.append((use + risk, code, f, hit, use, risk))
    rows.sort(key=lambda x: -x[0])

    L = ["# Persona-weighted issues (estimate, not measurement)", "",
         "## Assumptions", "", "| Assumption | Value | Status |", "|---|---|---|"]
    for k, v in th.items():
        L.append(f"| threshold `{k}` | {v} | assumption (references/issues.md) |")
    L += ["| weights | primary 3, secondary 2, peripheral 1 | assumption (Pruitt & Grudin 2003 method) |",
          "| who is affected | rules in `AFFECTS`, plus the archetype's `likely_issues` | direction from references; sizes are assumptions |",
          "| use / risk | `guard` personas (misuse, group T) count as risk; all others as use | assumption (references/resistance.md) |", "",
          "## Measured", "", f"{len(scan['screens'])} screen / locale / width combinations, "
          f"{sum(len(s['rows']) for s in scan['screens'].values())} states, {len(users)} personas.", "",
          "## Issues", "", "| Code | Issue | Personas | Score | Use | Risk | Evidence |", "|---|---|---|---|---|---|---|"]
    for score, code, f, hit, use, risk in rows:
        L.append(f"| {code} | {NAMES.get(code, code)} | {len(hit)} | {score:g} | {use:g} | {risk:g} | {f['evidence']} |")
    if not rows:
        L.append("| — | none above the thresholds | | | | | |")
    auto = ["K1", "K3", "K4", "K5", "K6", "K8", "K9", "K10", "K15", "K17", "K19", "K20", "K23"]
    if any("downloads" in r for s in scan["screens"].values() for r in s["rows"]):
        auto.append("K22")
    passed = [c for c in auto if c not in found] + sorted(c for c in checked_ok if c not in auto)
    L += ["", "## Passed (measured, below threshold)", "", ", ".join(f"{c} {NAMES[c]}" for c in passed) or "—", "",
          "## Most affected personas", "", "| Persona | Role | Weight | Issues |", "|---|---|---|---|"]
    per = collections.defaultdict(list)
    for _, code, _, hit, *_ in rows:
        for p in hit:
            per[p["id"]].append(code)
    byid = {p["id"]: p for p in users}
    for pid, codes in sorted(per.items(), key=lambda x: -sum(byid[x[0]].get("weight", 2) for _ in x[1]))[:15]:
        p = byid[pid]
        L.append(f"| {pid} | {p['title'].get('en', p['role'])} | {p.get('weight', 2)} | {', '.join(codes)} |")
    L += ["", "## Limits", "",
          "- Personas are hypotheses, not real users (Matthews et al. 2012). Confirm with 3–5 real users doing the same tasks before and after a fix.",
          "- Only the screens and tabs listed in scan.json were measured; states after computations need routes or an adapter.",
          "- Scores depend on weights and thresholds; run the sensitivity check in references/assumptions.md.",
          "- Resistance and misuse personas (groups S, T) are analogies from social-dilemma research, not observed users; never map them to real colleagues."]
    a.out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{len(rows)} issues -> {a.out}")


if __name__ == "__main__":
    main()
