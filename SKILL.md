---
name: persona-tech
description: 技術者向けのサイトやアプリを、仕事で使う人の人物像で点検するスキル。製品の特徴を整理し、188種類の人物像（技術者、解析担当、試験担当、UX、IT、統制、学生と教員、顧客、導入に反対する人、悪用する人）から合う人を選び、測った事実をもとに使いにくい点を見つけて順位を付ける。対象はCAE・計算ツール、測定データの解析、変換ツール、ダッシュボード、技術文書、社内の業務ツール。技術ツールのレビュー、使いにくい点の洗い出し、旧システムとの比較や反対意見への備え、改善の優先順位づけを頼まれたときに使う。Review a technical tool with archetypes from a 188-persona roster, find and rank usability problems from measured facts, and prepare for critics and comparisons with an old system.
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
1. **Fix the goals.** In one sentence each: what must an engineer be able to find out or do with the product (for example "get the deflection of a beam with their own values", "export a result someone else can check"). These become the expectations. Ask if unclear; do not invent goals. Then, **before measuring**, ask the owner which issues they expect (K-codes or plain words) and write down your own guesses; both go into `review.json` with a reason. If the owner gives none, record that; never fill in their guess, and never add predictions after seeing results.
2. **Collect sources for the population.** Who uses it (roles and rough shares), which languages (ja / en / de), devices and input methods. Prefer the user's own data (analytics, interviews). Anything without a source is an assumption. If there is user research, build the roles with **persona-builder** and export them (`export_spec.py --target tech`): each goal arrives with a check marker, which your adapter must be able to emit (`references/persona_schema.md`, "Adapter markers").
3. **Write the spec** (`spec.json`, see `references/persona_schema.md`). Start from the skeleton `profile_app.py` wrote (one role per selected archetype) and take tasks and expectations from the closest preset in `examples/presets/` (cae_simulation, calculator, measurement, converter, dashboard, docs_site, workflow, lab_planning; see `references/domains.md`). Roles that point to the roster (`examples/roster.json`, `references/roster.md`) take their titles in Japanese, English and German, weight, work stage, motive, stance, likely issues and own context from it.
4. **Generate personas.** `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json` (deterministic seed per id). Hand-write 5–20 **edge personas** the generator will not produce: no files of their own, expert who skips hints, reviewer who only sees an export, German decimal comma, second-language reader with and without machine translation, keyboard-only, screen reader, 200 % zoom, colour-vision deficiency, phone or small laptop, interrupted halfway, auditor asking for sources.
5. **Measure the screens** (layer 3). `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`. Script the clicks that reach result screens in the routes file and mark them `"results": true`. Add static findings you checked by grep or by hand (work lost on reload, undo, exports) to `facts.json`.
6. **Run the tasks.** Write a small adapter (see `examples/adapter_demo.py`) that does each persona's tasks the way they would — language, decimal separator, own data or example, input method — and returns what the product showed. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md`. Run at a phone width and a desktop width. Then run it once more with `--control` and `sabotage()` in the adapter, which breaks the product in the test page only: runs that still pass have expectations that cannot notice a wrong result. Strengthen them, or say so in the report.
7. **Score.** `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json --review review.json -o SCORE.md`. Each issue (K1–K27, `references/issues.md`) gets the personas it affects and a persona-weighted score (Pruitt & Grudin 2003), split into use and risk (misuse personas). The report starts with the assumptions table, lists what passed with what that pass does not show, and lists codes that were **not checked**. Check by hand what the scan cannot see — reproducibility (K21), mapping from the old tool (K24), answers to critics (K25), misuse guards (K26), contributing back (K27) — and record each in `facts.json`, including `"hit": false` when it passed.
8. **Doubt the result before reporting it** (`references/verification.md`). Repeat at least three findings by hand on the product, including one that passed; for the top issues write what would have to be true for them to be wrong and check that; list every decision you made for the owner. Record all of it in `review.json`; leave `confirmed` and `agrees` unset until it really happened.
9. **When something fails, decide whose error it is**: the product's or the expectation's. Fix one or the other and write down which, and why. Never silently loosen an expectation or a threshold.
10. **Propose fixes**: for each top issue, the change, the issues it addresses and an effort estimate. Separate wording and display fixes from new features that need approval.
11. **Report** with `references/report.md`: decisions that need the owner first, then measured facts, ranked issues with evidence, what passed, what was not checked, fixes, and limits. Offer the owner a short quiz on the report (about three items) if they will present or act on it; do not force it. Offer a ToDo table (order, score, effort, status) if asked.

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
- A pass shows one thing. Never write "no problems" or "all green"; write what was checked and what was not.
- The owner answers for the product, not the personas and not you: mark priorities and what to ship as their decision.
- LLM-generated personas are plausible text, not data (White et al. 2023). Draft with an LLM, then tie each attribute to a source or mark it as an assumption.
- Test every language on purpose with an explicit locale; read `references/pitfalls.md` before trusting results.
- Resistance and misuse personas (groups S, T) are analogies from social-dilemma research. Never map them to real colleagues; use them to decide what evidence, records, mappings and guards the product needs. Treat critics' objections as test cases.

## Files

- `scripts/profile_app.py` — ask the app-profile questions (ja / en / de), pick the archetypes that apply, list what was left out, suggest answers from a scan, write a spec skeleton (stdlib only).
- `scripts/make_personas.py` — generate task personas from a spec, optionally from the roster (stdlib only).
- `scripts/ux_scan.py` — measure screens and tabs with Playwright: inputs, buttons, tabs, disabled controls without a reason, hover-only help, sentence length, katakana share, unexplained abbreviations, empty screens, overflow and clipped labels, keyboard focus, audio/video without captions, export controls, outside hosts contacted.
- `scripts/run_tasks.py` — drive the real product with an adapter and check expectations by role, expertise, language and width; `--control` breaks the product on purpose to test the checks themselves.
- `scripts/score.py` — turn measurements into issues, assign affected personas, rank by weight; Markdown report with the assumptions table first, then passes, unchecked codes, predictions, decisions and spot checks (stdlib only).
- `examples/roster.json` — 188 archetypes in 20 groups with titles in ja / en / de, weight, stage, motive, stance, likely issues, applicability rules and, for groups S and T, reactions and countermeasures.
- `examples/profiles/` — four app profiles from narrow (designers only) to wide (customer-facing, regulated).
- `examples/presets/` — starter specs for eight kinds of technical tools.
- `examples/` — a small trilingual demo (a beam deflection calculator with two deliberate flaws), its spec, adapter, routes, facts and edge personas, used to self-test the scripts.
- `references/` — app profile, schema, roster, issues, verification, resistance and misuse, expertise, language, product types, assumptions, pitfalls, report template, bibliography.

## Packaging

`scripts/build_skill.py` checks this file's front matter against Claude's skill limits and writes `dist/persona-tech.skill` for upload; `--check` validates only.
