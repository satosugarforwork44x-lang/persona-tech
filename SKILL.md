---
name: persona-tech
description: Profile a technical site or app first, pick the fitting archetypes from a 188-persona roster (engineers, analysts, testers, UX, IT, governance, students and professors, customers, people who resist or misuse the tool; titles in ja/en/de), and use them to find and rank usability problems from measured facts — CAE and calculation tools, measurement analysis, converters, dashboards, documentation, internal workflows. Use when asked to review a technical tool with personas, find what is hard to use, prepare for critics and comparisons with an old system, or rank UX fixes.
---

# Persona-based review of technical sites and apps

Measure the product first, then let a weighted set of technical personas tell you whom each problem hurts and how much. Personas here are test fixtures, not marketing portraits.

Reply in the user's language. Keep every number traceable to a measurement or a source, or label it **assumption**.

## When this works, and when it does not

- It works for: simulation and calculation tools, measurement and data tools, file converters, dashboards, technical documentation, internal engineering workflows — anything where engineers must get a correct result quickly and pass it on.
- It does **not** replace real users. Personas cannot replace real user data and practitioners use them mainly to communicate (Matthews et al. 2012); data-rich personas beat assumption-based ones (Marshall et al. 2015). Say this in every report.
- Never report a problem from persona opinion alone. Every issue points to a measured number (layer 3 in `references/persona_schema.md`).

## Procedure

Track these as a task list.

0. **Profile the product, then pick who applies.** Ask the owner the app-profile questions (`references/app_profile.md`; `python3 scripts/profile_app.py --questions --lang ja`): who uses it, data sensitivity, delivery and network, what it replaces, voluntary or mandated, shared results, external outputs, regulations, languages, devices. Then `python3 scripts/profile_app.py profile.json -o selection.json --md SELECTION.md --spec spec.json`. A tool used only by designers is not reviewed with professors and customers; a tool that replaces a spreadsheet is reviewed with people who compare it with the spreadsheet. Show the owner what was left out and what unanswered questions would add.
1. **Fix the goals.** In one sentence each: what must an engineer be able to find out or do with the product (for example "get the deflection of a beam with their own values", "export a result someone else can check"). These become the expectations. Ask if unclear; do not invent goals.
2. **Collect sources for the population.** Who uses it (roles and rough shares), which languages (ja / en / de), devices and input methods. Prefer the user's own data (analytics, interviews). Anything without a source is an assumption. If there is user research, build the roles with **persona-builder** and export them (`export_spec.py --target tech`): each goal arrives with a check marker, which your adapter must be able to emit (`references/persona_schema.md`, "Adapter markers").
3. **Write the spec** (`spec.json`, see `references/persona_schema.md`). Start from the skeleton `profile_app.py` wrote (one role per selected archetype) and take tasks and expectations from the closest preset in `examples/presets/` (cae_simulation, calculator, measurement, converter, dashboard, docs_site, workflow, lab_planning; see `references/domains.md`). Roles that point to the roster (`examples/roster.json`, `references/roster.md`) take their titles in Japanese, English and German, weight, work stage, motive, stance, likely issues and own context from it.
4. **Generate personas.** `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json` (deterministic seed per id). Hand-write 5–20 **edge personas** the generator will not produce: no files of their own, expert who skips hints, reviewer who only sees an export, German decimal comma, second-language reader with and without machine translation, keyboard-only, screen reader, 200 % zoom, colour-vision deficiency, phone or small laptop, interrupted halfway, auditor asking for sources.
5. **Measure the screens** (layer 3). `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`. Script the clicks that reach result screens in the routes file and mark them `"results": true`. Add static findings you checked by grep or by hand (work lost on reload, undo, exports) to `facts.json`.
6. **Run the tasks.** Write a small adapter (see `examples/adapter_demo.py`) that does each persona's tasks the way they would — language, decimal separator, own data or example, input method — and returns what the product showed. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md`. Run at a phone width and a desktop width.
7. **Score.** `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json -o SCORE.md`. Each issue (K1–K27, `references/issues.md`) gets the personas it affects and a persona-weighted score (Pruitt & Grudin 2003), split into use and risk (misuse personas). The report starts with the assumptions table and lists what passed. Check by hand what the scan cannot see — reproducibility (K21), mapping from the old tool (K24), answers to critics (K25), misuse guards (K26), contributing back (K27) — and record each in `facts.json`, including `"hit": false` when it passed.
8. **When something fails, decide whose error it is**: the product's or the expectation's. Fix one or the other and write down which, and why. Never silently loosen an expectation or a threshold.
9. **Propose fixes**: for each top issue, the change, the issues it addresses and an effort estimate. Separate wording and display fixes from new features that need approval.
10. **Report** with `references/report.md`: measured facts, ranked issues with evidence, what passed, fixes, and limits. Offer a ToDo table (order, score, effort, status) if asked.

## Persona layers (details in `references/`)

| Layer | Use | Reference |
|---|---|---|
| Role and weight | Who decides with the tool daily (3), who helps or checks (2), who reads (1) | `persona_schema.md`, `roster.md` |
| Expertise and familiarity | Novice to expert in the domain; separately, how well they know this product | `expertise.md` |
| Work stage | Cross's six design stages; what they do with the result | `expertise.md` |
| Motive | Achievement, power (influence), affiliation (McClelland & Boyatzis 1982) | `expertise.md` |
| Language | Japanese, English, German: reading speed, readability, decimal comma, long compounds | `language.md` |
| Context | Device and width, input method, patience, read share, own data at hand | `persona_schema.md`, `assumptions.md` |
| Product type | Which layers and edge personas matter for each kind of technical tool | `domains.md` |
| App profile | Which of the 188 archetypes apply to this product at all | `app_profile.md` |
| Stance | Designed for (`target`), inspects (`reviewer`), resists and must be answered (`persuade`), misuses (`guard`) — from social-dilemma research | `resistance.md` |

## Rules

- **Never base a persona on an identifiable real person** (the user, colleagues, customers, suppliers). Use archetypes compiled from data (Blomkvist 2002). No names, sites, part numbers or customer names.
- Never put real internal data (measurements, CAD, customer files) in tests, screenshots or reports; use example or synthetic data.
- Engineers differ within one job title (Ferguson et al. 2017): vary goals, stage and pains.
- Weights, thresholds and behaviour sizes are assumptions unless a source gives them. Keep them visible in the spec and run the sensitivity check in `assumptions.md`.
- LLM-generated personas are plausible text, not data (White et al. 2023). Draft with an LLM, then tie each attribute to a source or mark it as an assumption.
- Test every language on purpose with an explicit locale; read `references/pitfalls.md` before trusting results.
- Resistance and misuse personas (groups S, T) are analogies from social-dilemma research. Never map them to real colleagues; use them to decide what evidence, records, mappings and guards the product needs. Treat critics' objections as test cases.

## Files

- `scripts/profile_app.py` — ask the app-profile questions (ja / en / de), pick the archetypes that apply, list what was left out, suggest answers from a scan, write a spec skeleton (stdlib only).
- `scripts/make_personas.py` — generate task personas from a spec, optionally from the roster (stdlib only).
- `scripts/ux_scan.py` — measure screens and tabs with Playwright: inputs, buttons, tabs, disabled controls without a reason, hover-only help, sentence length, katakana share, unexplained abbreviations, empty screens, overflow and clipped labels, keyboard focus, audio/video without captions, export controls, outside hosts contacted.
- `scripts/run_tasks.py` — drive the real product with an adapter and check expectations by role, expertise, language and width.
- `scripts/score.py` — turn measurements into issues, assign affected personas, rank by weight; Markdown report with the assumptions table first (stdlib only).
- `examples/roster.json` — 188 archetypes in 20 groups with titles in ja / en / de, weight, stage, motive, stance, likely issues, applicability rules and, for groups S and T, reactions and countermeasures.
- `examples/profiles/` — four app profiles from narrow (designers only) to wide (customer-facing, regulated).
- `examples/presets/` — starter specs for eight kinds of technical tools.
- `examples/` — a small trilingual demo (a beam deflection calculator with two deliberate flaws), its spec, adapter, routes, facts and edge personas, used to self-test the scripts.
- `references/` — app profile, schema, roster, issues, resistance and misuse, expertise, language, product types, assumptions, pitfalls, report template, bibliography.

## Packaging

`scripts/build_skill.py` checks this file's front matter against Claude's skill limits and writes `dist/persona-tech.skill` for upload; `--check` validates only.
