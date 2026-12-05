#!/usr/bin/env python3
"""Profile the product first, then pick the roster archetypes that fit it.

Usage:
    python3 profile_app.py --questions [--lang ja|en|de]          # print the questions
    python3 profile_app.py --template -o profile.json              # blank profile to fill in
    python3 profile_app.py profile.json [--from-scan scan.json] -o selection.json [--md SELECTION.md] [--spec spec.json]

A short app profile (who uses it, what data it handles, how it is deployed, what it replaces,
whether use is voluntary, whether results are shared ...) decides which of the 188 roster
archetypes apply (references/app_profile.md). A tool used only by designers should not be
reviewed with professors, customers and data engineers; a tool that replaces a spreadsheet
should be reviewed with people who compare it with the spreadsheet.

Each roster group and persona carries "applies": a list of OR'd clauses, each clause ANDs its
keys. Unanswered profile keys never match: the personas that depend on them are listed as
"excluded (unanswered)" so you can see what answering would add. "include" and "exclude"
lists in the profile override the rules. --from-scan suggests answers from ux_scan.py output
(languages, sound, file inputs, export controls, outside hosts); suggestions are printed,
never applied silently.

Writes: the selected and excluded archetypes with reasons, the checks that matter for them
(issue codes, references/issues.md), and a spec skeleton for make_personas.py.
Standard library only.
"""
from __future__ import annotations

import argparse
import collections
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# key: (kind, allowed values or None, question ja, en, de)
QUESTIONS = {
    "audience": ("list", ["design", "analysis", "test_quality", "materials", "electrical_software", "management",
                          "ux_team", "manufacturing", "customers", "suppliers", "academia", "public"],
                 "誰が使いますか（複数可）", "Who uses it (several allowed)?", "Wer nutzt es (mehrere möglich)?"),
    "product": ("one", ["cae_simulation", "calculator", "measurement", "converter", "dashboard", "docs_site", "workflow", "lab_planning"],
                "製品の種類は", "What kind of product is it?", "Welche Art von Produkt ist es?"),
    "fields": ("list", ["mechanics", "acoustics", "electromagnetics", "electrical", "chemistry", "biology", "statistics", "numerics", "computing"],
               "どの分野の知識を使いますか（複数可）", "Which fields of knowledge does it use?", "Welche Fachgebiete nutzt es?"),
    "data": ("one", ["public", "internal", "confidential", "personal"],
             "扱うデータのいちばん厳しい区分は", "Most sensitive data it handles?", "Sensibelste Daten, die es verarbeitet?"),
    "deploy": ("one", ["single_file", "desktop", "intranet", "saas"],
               "どう配りますか", "How is it delivered?", "Wie wird es bereitgestellt?"),
    "network": ("one", ["online", "restricted", "offline"],
                "使う場所の網は", "Network where it is used?", "Netzwerk am Einsatzort?"),
    "locales": ("list", ["ja", "en", "de"], "画面の言語（複数可）", "UI languages?", "Sprachen der Oberfläche?"),
    "devices": ("list", ["desktop", "laptop", "tablet", "phone", "shopfloor"],
                "使う端末（複数可）", "Devices it is used on?", "Geräte, auf denen es genutzt wird?"),
    "replaces": ("one", ["none", "spreadsheet", "legacy_system", "other_vendor", "manual"],
                 "置き換えるものは", "What does it replace?", "Was ersetzt es?"),
    "adoption": ("one", ["voluntary", "mandated"], "使うのは任意か、決まりか", "Is use voluntary or mandated?",
                 "Ist die Nutzung freiwillig oder vorgeschrieben?"),
    "shared": ("bool", None, "結果やライブラリを人と共有・再利用しますか", "Are results or libraries shared and reused by others?",
               "Werden Ergebnisse oder Bibliotheken geteilt und wiederverwendet?"),
    "outputs_external": ("bool", None, "結果が社外・審査・監査に出ますか", "Do results go to customers, reviews or audits?",
                         "Gehen Ergebnisse an Kunden, Reviews oder Audits?"),
    "automation": ("bool", None, "ほかの仕組みとの連携・一括処理が要りますか", "Is batch processing or integration with other systems needed?",
                   "Werden Stapelverarbeitung oder Anbindung an andere Systeme gebraucht?"),
    "regulated": ("list", ["functional_safety", "chemicals", "export", "quality_mgmt", "privacy", "ip"],
                  "関わる規制（複数可、なければ空）", "Regulations involved (empty if none)?", "Betroffene Vorschriften (leer, wenn keine)?"),
    "long_compute": ("bool", None, "10 秒を超える計算がありますか", "Are there computations longer than 10 s?",
                     "Gibt es Berechnungen über 10 s?"),
    "file_input": ("bool", None, "利用者のファイルを読みますか", "Does it read the user's files?", "Liest es Dateien der Nutzer?"),
    "media": ("list", ["sound", "color_coded"], "音や色だけで伝える情報がありますか（複数可）", "Does it convey information by sound or colour?",
              "Vermittelt es Informationen über Ton oder Farbe?"),
    "ai_use_likely": ("bool", None, "利用者が AI に結果を貼り付けそうですか", "Are users likely to paste results into an AI chat?",
                      "Werden Nutzer Ergebnisse wahrscheinlich in einen KI-Chat kopieren?"),
    "team_size": ("int", None, "使う人のおおよその人数", "Rough number of users?", "Ungefähre Zahl der Nutzer?"),
    "hiring": ("list", ["mid_career", "students"], "新しく加わる人（複数可）", "Who joins the user group?", "Wer kommt neu dazu?"),
    "review": ("list", ["ux", "governance"], "どの目でも見ますか（UX の専門家、ガバナンス）", "Extra review lenses (UX experts, governance)?",
               "Zusätzliche Prüfperspektiven (UX, Governance)?"),
}
ALIASES = {"users": "audience"}   # alternative key names accepted in profile.json
CHECKS = {  # how to check codes that need a hand or task check (references/issues.md)
    "K2": "close and reopen mid-task; is the work still there or are you warned?",
    "K12": "open an export: version, inputs, assumptions and sources present?",
    "K16": "remove something, then try to undo",
    "K19": "ux_scan ext_hosts; list every place data leaves the machine; who can see shared items?",
    "K20": "run with the network cut and in the oldest allowed browser",
    "K21": "can a result be reproduced from what is saved with it (version, inputs, settings)?",
    "K22": "is there a machine-readable export (CSV/JSON) or a scripted path?",
    "K23": "anything told only by sound or only by colour? (ux_scan media_no_text; look at legends)",
    "K24": "same example in the old tool and the new one: same answer? a name/unit mapping?",
    "K25": "can a critic find the validation, limits, known differences and a place to object?",
    "K26": "enter out-of-range or nonsense values; is it refused or warned, and are edits logged?",
    "K27": "how many steps to contribute back to a shared library; is the contributor credited?",
}


def match_one(prof: dict, key: str, want) -> bool | None:
    """True / False, or None when the profile does not answer this key."""
    if key == "always":
        return bool(want)
    neg = key.startswith("not_")
    if neg:
        key = key[4:]
    if key.startswith("min_"):
        v = prof.get(key[4:])
        res = None if v is None else v >= want
    elif key == "multi_audience":
        v = prof.get("audience")
        res = None if v is None else (len(v) > 1) == want
    else:
        v = prof.get(key)
        if v is None:
            res = None
        elif isinstance(want, bool):
            res = bool(v) == want
        elif isinstance(want, list):
            res = bool(set(v) & set(want)) if isinstance(v, list) else v in want
        else:
            res = want in v if isinstance(v, list) else v == want
    return None if res is None else (not res if neg else res)


def applies(prof: dict, clauses: list) -> tuple[bool, list[str], set[str]]:
    """Return (applies, matched clause texts, unanswered keys that blocked a clause)."""
    hit, missing = [], set()
    for cl in clauses:
        vals = {k: match_one(prof, k, w) for k, w in cl.items()}
        if all(v is True for v in vals.values()):
            hit.append(", ".join(f"{k}={w}" for k, w in cl.items()))
        elif not any(v is False for v in vals.values()):
            missing |= {("audience" if k == "multi_audience" else k.removeprefix("not_").removeprefix("min_")) for k, v in vals.items() if v is None}
    return bool(hit), hit, missing


def suggest_from_scan(scan: dict) -> dict:
    sug: dict = {}
    locs = sorted({k.split("|")[0].split("-")[0] for k in scan.get("screens", {})})
    if locs:
        sug["locales"] = locs
    rows = [r for s in scan.get("screens", {}).values() for r in s["rows"]]
    if any(r.get("media", 0) for r in rows):
        sug["media"] = ["sound"]
    if any(r.get("file_inputs", 0) for r in rows):
        sug["file_input"] = True
    hosts = sorted({h for s in scan.get("screens", {}).values() for h in s.get("ext_hosts", [])})
    if hosts:
        sug["network"] = "online"
        sug["_outside_hosts"] = hosts
    if not any(r.get("downloads", 0) for r in rows):
        sug["_no_export_control"] = True
    return sug


def select(prof: dict, roster: dict) -> dict:
    groups = roster["groups"]
    inc, exc = set(prof.get("include", [])), set(prof.get("exclude", []))
    sel, out, unans = [], [], collections.Counter()
    for p in roster["personas"]:
        rules = p.get("applies") or groups.get(p["group"], {}).get("applies", [{"always": True}])
        ok, why, missing = applies(prof, rules)
        if p["id"] in exc:
            ok, why = False, ["excluded in profile"]
        elif p["id"] in inc:
            ok, why = True, why or ["included in profile"]
        row = {"id": p["id"], "group": p["group"], "title": p["title"], "weight": p["weight"],
               "stance": p.get("stance", "target"), "likely_issues": p.get("likely_issues", [])}
        if ok:
            sel.append({**row, "why": why})
        else:
            reason = "unanswered: " + ", ".join(sorted(missing)) if missing else "does not fit the profile"
            unans.update(missing)
            out.append({**row, "why": reason})
    codes = collections.Counter()
    for p in sel:
        for c in p["likely_issues"]:
            codes[c] += p["weight"]
    return {"selected": sel, "excluded": out, "unanswered": dict(unans), "issue_weight": dict(codes.most_common())}


def spec_skeleton(prof: dict, sel: list, count: int | None, roster_ref: str) -> dict:
    locs = prof.get("locales") or ["en"]
    dev = [d for d in prof.get("devices", ["desktop", "laptop"]) if d in ("desktop", "laptop", "phone", "tablet")] or ["desktop"]
    ctx = {"lang": {l: round(1 / len(locs), 3) for l in locs}, "device": {d: round(1 / len(dev), 3) for d in dev}}
    total = sum(p["weight"] for p in sel) or 1
    return {
        "seed": prof.get("name", "profile"),
        "note": "Generated by profile_app.py. Shares follow roster weights (assumption). Add tasks and expectations per role.",
        "roster": roster_ref,
        "count": count or max(len(sel), 2 * len(sel)),
        "sources": {"PROFILE": f"app profile '{prof.get('name', '')}' (answers by the product owner)"},
        "roles": [{"role": p["id"].lower(), "roster": p["id"], "share": round(p["weight"] / total, 4),
                   "has_data": 0.5, "sources": ["PROFILE"], "context": ctx, "tasks": [], "expect": []} for p in sel],
    }


def to_md(prof: dict, res: dict, roster: dict, sug: dict | None) -> str:
    G = roster["groups"]
    st = collections.Counter(p["stance"] for p in res["selected"])
    L = [f"# Persona selection for '{prof.get('name', '')}'", "",
         f"{len(res['selected'])} of {len(roster['personas'])} archetypes apply "
         f"(target {st['target']}, reviewer {st['reviewer']}, persuade {st['persuade']}, guard {st['guard']}).", "",
         "## Profile", "", "| Key | Answer |", "|---|---|"]
    for k in QUESTIONS:
        L.append(f"| {k} | {prof.get(k, '— (unanswered)')} |")
    if sug:
        L += ["", "## Suggested from the scan (not applied)", ""] + [f"- {k}: {v}" for k, v in sug.items()]
    by = collections.defaultdict(list)
    for p in res["selected"]:
        by[p["group"]].append(p)
    L += ["", "## Selected", "", "| Group | ID | Archetype | W | Stance | Why |", "|---|---|---|---|---|---|"]
    for g in G:
        for p in by.get(g, []):
            L.append(f"| {g} {G[g]['en']} | {p['id']} | {p['title']['en']} / {p['title']['ja']} | {p['weight']} | {p['stance']} | {'; '.join(p['why'])} |")
    gx = collections.Counter(p["group"] for p in res["excluded"])
    L += ["", "## Excluded (by group)", "", "| Group | Excluded | Main reason |", "|---|---|---|"]
    for g in G:
        if gx[g]:
            reasons = collections.Counter(p["why"] for p in res["excluded"] if p["group"] == g).most_common(1)[0][0]
            L.append(f"| {g} {G[g]['en']} | {gx[g]} | {reasons} |")
    if res["unanswered"]:
        L += ["", "Answering these would add personas: " + ", ".join(f"{k} ({n})" for k, n in sorted(res["unanswered"].items(), key=lambda x: -x[1]))]
    L += ["", "## Checks that matter most (weight of selected personas likely affected)", "", "| Code | Weight | How to check |", "|---|---|---|"]
    for c, w in list(res["issue_weight"].items())[:14]:
        L.append(f"| {c} | {w} | {CHECKS.get(c, 'measured by ux_scan.py / score.py')} |")
    L += ["", "Applicability rules and weights are assumptions (references/app_profile.md). Groups S and T are analogies "
          "from social-dilemma research, not observed users (references/resistance.md)."]
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("profile", nargs="?", type=Path)
    ap.add_argument("--roster", type=Path, default=ROOT / "examples/roster.json")
    ap.add_argument("--from-scan", type=Path)
    ap.add_argument("--questions", action="store_true")
    ap.add_argument("--template", action="store_true")
    ap.add_argument("--lang", default="ja", choices=["ja", "en", "de"])
    ap.add_argument("--count", type=int)
    ap.add_argument("-o", "--out", type=Path, default=Path("selection.json"))
    ap.add_argument("--md", type=Path)
    ap.add_argument("--spec", type=Path)
    a = ap.parse_args()
    li = {"ja": 2, "en": 3, "de": 4}[a.lang]
    if a.questions:
        for k, q in QUESTIONS.items():
            print(f"- {k}: {q[li]}" + (f"  [{' | '.join(q[1])}]" if q[1] else f"  [{q[0]}]"))
        return
    if a.template:
        tpl = {"name": "", **{k: None for k in QUESTIONS}, "include": [], "exclude": []}   # null = not answered yet
        a.out.write_text(json.dumps(tpl, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"template -> {a.out}")
        return
    if not a.profile:
        ap.error("profile.json is required (or use --questions / --template)")
    prof = json.loads(a.profile.read_text(encoding="utf-8"))
    for alias, key in ALIASES.items():   # e.g. "users" for "audience"
        if alias in prof and key not in prof:
            prof[key] = prof.pop(alias)
    bad = [f"{k}={v}" for k, v in prof.items() if k in QUESTIONS and QUESTIONS[k][1] and v is not None
           and any(x not in QUESTIONS[k][1] for x in (v if isinstance(v, list) else [v]))]
    if bad:
        raise SystemExit("unknown values: " + ", ".join(bad))
    prof = {k: v for k, v in prof.items() if v is not None}
    roster = json.loads(a.roster.read_text(encoding="utf-8"))
    sug = suggest_from_scan(json.loads(a.from_scan.read_text(encoding="utf-8"))) if a.from_scan else None
    res = select(prof, roster)
    res["profile"], res["suggested"] = prof, sug
    a.out.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if a.md:
        a.md.write_text(to_md(prof, res, roster, sug), encoding="utf-8")
    if a.spec:
        ref = os.path.relpath(a.roster.resolve(), a.spec.resolve().parent)
        a.spec.write_text(json.dumps(spec_skeleton(prof, res["selected"], a.count, ref), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"selected {len(res['selected'])} of {len(roster['personas'])} -> {a.out}")


if __name__ == "__main__":
    main()
