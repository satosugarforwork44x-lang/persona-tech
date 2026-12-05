#!/usr/bin/env python3
"""Generate personas for technical sites and apps from a spec.

Usage:
    python3 make_personas.py spec.json -o personas.json [--edge edge.json] [--roster ../examples/roster.json]

Standard library only. Every random draw is seeded from the persona id, so adding
personas never reshuffles the others (see references/pitfalls.md).

A persona here is a test fixture: role, weight, expertise, tool familiarity, work stage,
motive, language and work context, the tasks it tries and what must happen
(references/persona_schema.md). With --roster, roles that name a roster id ("roster": "P001")
take their titles in ja / en / de, weight, stage, motive, stance, likely issues and the
archetype's own context from the roster. scripts/profile_app.py writes such a spec from an
app profile.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path
from typing import Any

DEVICE_WIDTH = {"desktop": 1440, "laptop": 1366, "tablet": 1024, "phone": 390}   # assumption
PASS = ("hearing", "vision", "network", "browser")   # context facts copied as they are (from roster "context")
L2_FACTOR = {"speed": 0.6, "read_share": 0.8}                    # assumption (references/language.md)
MT_FACTOR = {"speed": 0.5, "read_share": 0.7}                    # assumption
READING = {  # references/assumptions.md
    "ja": {"unit": "chars", "min": 300, "mode": 653, "max": 1200},
    "en": {"unit": "words", "min": 200, "mode": 238, "max": 400},
    "de": {"unit": "words", "min": 200, "mode": 238, "max": 400},
}
EXPERTISE_FAMILIARITY = {"novice": -0.8, "intermediate": 0.0, "expert": 0.5}  # assumption (direction only)


def pick(rng: random.Random, weights: dict[str, float]) -> str:
    keys = list(weights)
    return rng.choices(keys, weights=[weights[k] for k in keys])[0]


def get_path(obj: dict, path: str) -> Any:
    for part in path.split("."):
        if not isinstance(obj, dict) or part not in obj:
            return None
        obj = obj[part]
    return obj


def holds(cond: dict, persona: dict) -> bool:
    """A condition like {"field": "context.lang", "op": "==", "value": "de"}."""
    v = get_path(persona, cond["field"])
    if v is None:
        return False
    op, ref = cond.get("op", "=="), cond["value"]
    ops = {"==": lambda: v == ref, "!=": lambda: v != ref, ">": lambda: v > ref, "<": lambda: v < ref,
           ">=": lambda: v >= ref, "<=": lambda: v <= ref, "in": lambda: v in ref}
    return ops[op]()


def make_context(rng: random.Random, ctx: dict, reading: dict, familiarity: float) -> dict:
    lang = pick(rng, ctx.get("lang", {"en": 1.0}))
    device = pick(rng, ctx.get("device", {"desktop": 0.6, "laptop": 0.35, "phone": 0.05}))
    r = reading.get(lang, READING.get(lang, READING["en"]))
    l2 = rng.random() < ctx.get("l2", 0.0)
    mt = l2 and rng.random() < ctx.get("translate", 0.0)
    speed = rng.triangular(r["min"], r["max"], r["mode"])
    lo, hi = ctx.get("read_share", [0.2, 0.45])
    share = rng.uniform(lo, hi)
    for on, f in ((l2, L2_FACTOR), (mt, MT_FACTOR)):
        if on:
            speed *= f["speed"]
            share *= f["read_share"]
    plo, phi = ctx.get("patience_s", [60, 600])
    patience = rng.lognormvariate(math.log(math.sqrt(plo * phi)), 0.45) * max(0.5, 1 + 0.1 * familiarity)  # assumption
    return {
        "lang": lang, "l2": l2, "translate": mt, "device": device,
        "width": ctx.get("width", {}).get(device, DEVICE_WIDTH[device]),
        "input": pick(rng, ctx.get("input", {"mouse": 0.9, "keyboard": 0.04, "screen_reader": 0.02, "zoom200": 0.04})),
        "patience_s": round(patience), "speed": round(speed), "speed_unit": r["unit"], "read_share": round(min(0.95, share), 2),
        **{k: ctx[k] for k in PASS if k in ctx},
    }


def roster_defaults(role: dict, roster: dict) -> dict:
    rid = role.get("roster")
    if not rid:
        return role
    base = next((p for p in roster.get("personas", []) if p["id"] == rid), None)
    if base is None:
        raise SystemExit(f"roster id {rid} not found")
    merged = {"title": base["title"], "weight": base["weight"], "stage": base["stage"], "group": base.get("group"),
              "stance": base.get("stance"), "likely_issues": base.get("likely_issues"),
              "motive": {base["motive"]: 1.0} if base.get("motive") else None,
              "expertise": {base["expertise"]: 1.0} if base.get("expertise") in EXPERTISE_FAMILIARITY else None}
    out = {**{k: v for k, v in merged.items() if v is not None}, **role}
    # the archetype's own context (one-handed, offline PC, reads in German ...) wins over the role's general mix
    out["context"] = {**role.get("context", {}), **base.get("context", {})}
    return out


def build(spec: dict, roster: dict) -> dict:
    seed = str(spec.get("seed", "persona-tech"))
    reading = {**READING, **spec.get("reading", {})}
    roles = [roster_defaults(r, roster) for r in spec["roles"]]
    total = sum(r.get("share", 1.0) for r in roles)
    users = []
    n = 0
    for role in roles:
        count = max(1, round(spec.get("count", 100) * role.get("share", 1.0) / total))
        for i in range(count):
            pid = f"T{n:04d}"
            n += 1
            rng = random.Random(f"{seed}:{role['role']}:{i}")
            exp = pick(rng, role.get("expertise", {"intermediate": 1.0}))
            fam = round(max(-2.5, min(2.5, rng.gauss(EXPERTISE_FAMILIARITY[exp] + role.get("familiarity", 0.0), 0.8))), 2)
            title = role.get("title", role["role"])
            p = {
                "id": pid, "kind": "task", "role": role["role"],
                "title": title if isinstance(title, dict) else {"en": title},
                "weight": role.get("weight", 2), "group": role.get("group"), "roster": role.get("roster"),
                "stance": role.get("stance", "target"), "likely_issues": list(role.get("likely_issues", [])),
                "expertise": exp, "tool_familiarity": fam,
                "stage": role.get("stage", []), "motive": pick(rng, role.get("motive", {"achievement": 1.0})),
                "has_data": rng.random() < role.get("has_data", 0.5),
                "ux_role": bool(role.get("ux_role", False)),
                "context": make_context(rng, role.get("context", {}), reading, fam),
                "sources": role.get("sources", []),
                "tasks": list(role.get("tasks", [])),
                "expect": {"must": [], "must_not": [], "max_steps": role.get("max_steps")},
            }
            for rule in role.get("expect", []):
                if all(holds(c, p) for c in rule.get("when", [])):
                    for k in ("must", "must_not"):
                        p["expect"][k] += rule.get(k, [])
                    if rule.get("max_steps"):
                        p["expect"]["max_steps"] = rule["max_steps"]
            users.append(p)
    return {
        "users": users,
        "assumptions": {"device_width": DEVICE_WIDTH, "l2": L2_FACTOR, "translate": MT_FACTOR, "reading": reading,
                        "familiarity_by_expertise": EXPERTISE_FAMILIARITY,
                        "note": "Directions come from sources; sizes and shares are assumptions (references/assumptions.md)."},
        "sources": spec.get("sources", {}),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", type=Path)
    ap.add_argument("-o", "--out", type=Path, default=Path("personas.json"))
    ap.add_argument("--edge", type=Path, help="hand-written edge personas to append (JSON list)")
    ap.add_argument("--roster", type=Path, help="roster.json for roles that name a roster id")
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    roster_path = a.roster or (Path(spec["roster"]) if spec.get("roster") else None)
    if roster_path and not roster_path.is_absolute() and not roster_path.exists():
        roster_path = a.spec.parent / roster_path
    roster = json.loads(roster_path.read_text(encoding="utf-8")) if roster_path else {}
    res = build(spec, roster)
    if a.edge:
        res["users"] += json.loads(a.edge.read_text(encoding="utf-8"))
    a.out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"users {len(res['users'])}  -> {a.out}")


if __name__ == "__main__":
    main()
