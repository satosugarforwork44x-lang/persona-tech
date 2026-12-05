# persona-tech

[日本語](README.md) · **English** · [Deutsch](README.de.md)

A skill for building source-grounded personas of engineers (design, analysis, test, quality) and UX people, and using them to find and rank what is hard to use in technical websites and apps — from measured facts. It works for CAE and calculation tools, measurement analysis, file converters, dashboards, technical documentation and internal engineering workflows.

It follows the same shape as its sister skill [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) (general users), adapted to technical tools.

## What it does

| Step | Content |
|---|---|
| Build personas | Role and weight, domain expertise, familiarity with this tool, design stage (six stages), motive (achievement, power, affiliation), language (Japanese, English, German), device and width, input method (mouse, keyboard only, screen reader, 200 % zoom), whether they have their own data |
| Measure screens | Counts of fields, buttons and tabs, disabled controls with no reason, hover-only help, sentence length, katakana share, unexplained abbreviations, empty screens, overflow and clipped labels, keyboard focus (3 languages × 2 widths) |
| Run tasks on the real product | Each persona works the way they would (language, German decimal comma, own data or example) and expectations are checked |
| Rank | For each issue (K1–K18): the personas it affects and the sum of their weights (score). Assumptions table first; passed checks and limits included |
| 100-archetype roster | Design, analysis, test, materials, electrical, management, UX and edge contexts; titles in Japanese, English and German |

## Principles

- Personas are **people for testing**, not marketing portraits.
- **Measured facts first, personas second.** No issue is reported from persona opinion alone (Matthews et al. 2012).
- Engineers differ within one job title (Ferguson et al. 2017). Personas vary by expertise, design stage, motive and language rather than personality.
- Every number has a source; anything without one is labelled an assumption. Weights and thresholds are assumptions too.
- No persona is based on a real person (yourself, colleagues, customers, suppliers). Real internal data never goes into tests, screenshots or reports.

## Usage

As a skill: add this repository folder to Claude as a skill (`SKILL.md` is the entry point).

Scripts only:

```bash
pip install playwright && playwright install chromium
cd examples && ./selftest.sh        # runs everything on the demo (reports in /tmp/pt-selftest)
```

On your own product:

1. Pick the closest preset in `examples/presets/` and write `spec.json` (roles, shares, languages, devices, tasks, expectations; `"roster": "P001"` uses the 100-archetype roster)
2. `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json`
3. `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`
4. Write `adapter.py` for your product (`examples/adapter_demo.py` is the model)
5. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md`
6. `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json -o SCORE.md`

## Contents

| Path | Content |
|---|---|
| `SKILL.md` | Procedure and rules |
| `references/persona_schema.md` | Persona fields (role, persona and measured-data layers); edge personas to write by hand |
| `references/roster.md` | 100 archetypes (Japanese, English, German) |
| `references/issues.md` | Issue codes K1–K18, how they are measured, thresholds, who is affected |
| `references/expertise.md` | Expertise, design stage, motive, diversity of engineers |
| `references/language.md` | Japanese, English and German: reading speed, readability, decimal separator, long compounds |
| `references/domains.md` | Starting points per product type (CAE, calculator, measurement, converter, dashboard, docs, workflow, lab planning) |
| `references/assumptions.md` | Assumptions and sources |
| `references/pitfalls.md` | Pitfalls (headless browser locale, decimal comma, hidden tabs, real data in tests, and more) |
| `references/report.md` | Report and ToDo template |
| `references/bibliography.md` | Bibliography (PDFs not included, copyright) |
| `scripts/` | Generate, measure, run tasks, score (Python; generator and scoring use the standard library only) |
| `examples/roster.json` | The 100 archetypes, machine-readable |
| `examples/presets/` | Starter specs for the eight product types |
| `examples/` | A small trilingual demo (a beam deflection calculator with two deliberate flaws), its spec, adapter, routes, hand-checked facts, edge personas and a self-test |

## Limits

- Personas do not replace real users. Confirm with 3–5 real users doing the same tasks before and after a fix.
- Only the screens and tabs you open are measured. Screens after a computation need steps in the routes file or the adapter.
- Scores change with weights and thresholds. Report the sensitivity check (`references/assumptions.md`) with them.

## License

MIT (see `LICENSE`). The papers listed in `references/bibliography.md` are not included.
