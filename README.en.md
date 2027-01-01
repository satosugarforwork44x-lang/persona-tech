# persona-tech

[日本語](README.md) · **English** · [Deutsch](README.de.md)

A skill for building source-grounded personas of engineers (design, analysis, test, quality) and UX people, and using them to find and rank what is hard to use in technical websites and apps — from measured facts. It works for CAE and calculation tools, measurement analysis, file converters, dashboards, technical documentation and internal engineering workflows.

It follows the same shape as its sister skill [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) (general users), adapted to technical tools. [persona-biz](https://github.com/satosugarforwork44x-lang/persona-biz), which reviews business cases, draws on these archetypes for its technical panel.

## What you get

- **Many viewpoints**: from 188 archetypes, only those who fit the product are chosen. Bundled examples: 51 for a tool used only by designers, 95 for a university lab, 99 for a calculator, 133 for a customer SaaS
- **Fewer tokens**: screen facts are counted by a script and only the result is read. Well-known public web app 2048: 61,277 characters of source, 1,515 characters of scan (about 2.5%)
- **Repeatable**: selection follows fixed rules, so the same answers choose the same people (checked twice for all 4 bundled profiles). The screen scan matched on both runs

How this was measured: [docs/EFFECTS.md](docs/EFFECTS.md) (measured 2027-01-01)

## What it does

| Step | Content |
|---|---|
| Profile the app and pick who applies | Answer 21 questions (Japanese, English, German) and only the fitting archetypes of 188 are picked; the report lists what was left out and what answering would add. A designers-only tool gets 51, a customer-facing regulated one 133 (the four example profiles) |
| Build personas | Role and weight, domain expertise, familiarity with this tool, design stage (six stages), motive (achievement, power, affiliation), language (Japanese, English, German), device and width, input method (mouse, keyboard only, screen reader, 200 % zoom), whether they have their own data |
| Measure screens | Counts of fields, buttons and tabs, disabled controls with no reason, hover-only help, sentence length, katakana share, unexplained abbreviations, empty screens, overflow and clipped labels, keyboard focus (3 languages × 2 widths) |
| Run tasks on the real product | Each persona works the way they would (language, German decimal comma, own data or example) and expectations are checked |
| Rank | For each issue (K1–K27): the personas it affects and the sum of their weights (score), split into use and misuse risk. Assumptions table first; passed checks and limits included |
| 188-archetype roster | Design, analysis, test, materials, electrical, management, UX and edge contexts, plus mid-career hires, domain experts, students, professors, IT and data, governance, regulation, manufacturing, customers, work situation and body, reactions and resistance (critics, people comparing with the old system, free riders …) and misuse (tweaking inputs until a check passes, pasting results into an AI …); titles in Japanese, English and German |

## Principles

- Personas are **people for testing**, not marketing portraits.
- **Measured facts first, personas second.** No issue is reported from persona opinion alone (Matthews et al. 2012).
- Engineers differ within one job title (Ferguson et al. 2017). Personas vary by expertise, design stage, motive and language rather than personality.
- Every number has a source; anything without one is labelled an assumption. Weights and thresholds are assumptions too.
- **Not everyone at once.** Profile the app first and review with the archetypes that fit (`references/app_profile.md`).
- Reaction, resistance and misuse personas are analogies from social-dilemma research. Never map them to real colleagues; treat criticism as a test case first (`references/resistance.md`).
- No persona is based on a real person (yourself, colleagues, customers, suppliers). Real internal data never goes into tests, screenshots or reports.

## Usage

To build roles from user research, make design personas with [persona-builder](https://github.com/satosugarforwork44x-lang/persona-builder) first and export them with `export_spec.py --target tech`. Each goal arrives with a check marker that your adapter must be able to read from the screen ("Adapter markers" in `references/persona_schema.md`).


As a skill: add this repository folder to Claude as a skill (`SKILL.md` is the entry point).

Scripts only:

```bash
pip install playwright && playwright install chromium
python3 scripts/check_docs.py      # README and SKILL match the repository (paths, counts)
cd examples && ./selftest.sh        # runs everything on the demo (reports in /tmp/pt-selftest)
```

On your own product:

1. Profile the app: see the questions with `python3 scripts/profile_app.py --questions --lang en` and write `profile.json` (models in `examples/profiles/`)
2. `python3 scripts/profile_app.py profile.json -o selection.json --md SELECTION.md --spec spec.json` (who applies, and a spec skeleton)
3. Add tasks and expectations from the closest preset in `examples/presets/` to `spec.json`, then `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json`
4. `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`
5. Write `adapter.py` for your product (`examples/adapter_demo.py` is the model)
6. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md` (run it again with `--control` to break the product on purpose and see whether the expectations notice)
7. `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json --review review.json -o SCORE.md` (issues, passes, not checked, predictions, decisions)

## Contents

| Path | Content |
|---|---|
| `docs/EFFECTS.md` | How the effects were measured, and the results |
| `SKILL.md` | Procedure and rules |
| `references/persona_schema.md` | Persona fields (role, persona and measured-data layers); edge personas to write by hand |
| `references/app_profile.md` | App-profile questions (Japanese, English, German) and the rules that pick archetypes |
| `references/roster.md` | 188 archetypes (Japanese, English, German) |
| `references/resistance.md` | Reaction, resistance and misuse personas, the social-dilemma research behind them, and what the product needs |
| `references/issues.md` | Issue codes K1–K27, how they are measured, thresholds, who is affected |
| `references/expertise.md` | Expertise, design stage, motive, diversity of engineers |
| `references/language.md` | Japanese, English and German: reading speed, readability, decimal separator, long compounds |
| `references/domains.md` | Starting points per product type (CAE, calculator, measurement, converter, dashboard, docs, workflow, lab planning) |
| `references/assumptions.md` | Assumptions and sources |
| `references/pitfalls.md` | Pitfalls (headless browser locale, decimal comma, hidden tabs, real data in tests, and more) |
| `references/verification.md` | Checking the review itself: predictions first, control run, spot checks, decisions made for the owner |
| `references/report.md` | Report and ToDo template |
| `references/bibliography.md` | Bibliography (PDFs not included, copyright) |
| `scripts/` | Select, generate, measure, run tasks, score (Python; selection, generation and scoring use the standard library only) |
| `examples/roster.json` | The 188 archetypes, machine-readable (with applicability rules, stance, reactions and countermeasures) |
| `examples/profiles/` | Four example app profiles (designers only to customer-facing and regulated) |
| `examples/presets/` | Starter specs for the eight product types |
| `examples/` | A small trilingual demo (a beam deflection calculator with two deliberate flaws), its spec, adapter, routes, hand-checked facts, edge personas and a self-test |

## Install as a Claude skill

```bash
python3 scripts/build_skill.py          # checks SKILL.md and writes dist/persona-tech.skill
python3 scripts/build_skill.py --check  # check only
```

- **Claude (app)**: add `dist/persona-tech.skill` as a skill, where your organisation allows uploads. A skill with the same name is replaced as a whole.
- **Claude Code**: unzip it and put the `persona-tech/` folder in `~/.claude/skills/` (personal) or a project's `.claude/skills/`.
- Checked: `name` in lowercase letters, digits and hyphens, at most 64 characters; `description` at most 1,024 characters, no angle brackets. `.git`, `dist` and caches are left out.

## Limits

- Personas do not replace real users. Confirm with 3–5 real users doing the same tasks before and after a fix.
- Only the screens and tabs you open are measured. Screens after a computation need steps in the routes file or the adapter.
- Scores change with weights and thresholds. Report the sensitivity check (`references/assumptions.md`) with them.

## License

MIT (see `LICENSE`). The papers listed in `references/bibliography.md` are not included.
