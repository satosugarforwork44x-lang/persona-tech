# Persona schema

A persona is a test fixture: an archetype of goals, work situation and skills, compiled from data, with expectations written before the test runs (Blomkvist 2002; Pruitt & Grudin 2003). It is not a real or average person.

Keep three layers apart, as practitioners need them apart (Matthews et al. 2012):

1. **Role** — what job the person does (from the roster).
2. **Persona** — goals, stage of work, motive, skills and context.
3. **Data** — what you measured on the product (`scripts/ux_scan.py`, `scripts/run_tasks.py`). Problems are reported only when tied to this layer.

## Task user (works through the product)

| Field | Meaning | Example |
|---|---|---|
| `id` | Stable id; also the random seed | `T0017` |
| `role` | Role from the spec or roster | `design_novice`, `cae_analyst`, `ux_writer` |
| `title` | One line in `ja`, `en`, `de` | `{"en": "Design engineer, new (mechanical graduate)", …}` |
| `weight` | 3 primary (decides with the tool daily), 2 secondary (helps or checks), 1 peripheral (reads or uses rarely) | `3` |
| `expertise` | `novice` / `intermediate` / `expert` in the domain | `novice` |
| `tool_familiarity` | z-score: how well they know this product | `-1.2` |
| `stage` | Cross design stages they work in: 1 clarify objectives, 2 functions, 3 requirements, 4 alternatives, 5 evaluate, 6 details | `[3, 6]` |
| `motive` | `achievement`, `power`, `affiliation` (McClelland & Boyatzis 1982) | `achievement` |
| `context.lang` | Language they read (`ja`, `en`, `de`) | `de` |
| `context.l2` | Reads the UI in a second language | `true` |
| `context.translate` | Uses machine translation | `false` |
| `context.device` | `desktop`, `laptop`, `phone` | `laptop` |
| `context.width` | Viewport width in px | `1366` |
| `context.input` | `mouse`, `keyboard`, `touch`, `screen_reader`, `zoom200` | `keyboard` |
| `context.patience_s` | Seconds before giving up on a step | `180` |
| `context.speed` | Reading speed (chars/min for `ja`, words/min for `en`, `de`) | `653` |
| `context.read_share` | Share of text actually read | `0.25` |
| `has_data` | Has their own input files at hand (`false`: must try with examples) | `false` |
| `tasks` | Tasks they try, from the spec | `["find_tool", "load_example", "compute", "export"]` |
| `expect` | What must and must not happen | `{"must": ["[result]"], "must_not": ["[error]"], "max_steps": 6}` |
| `roster` | Roster archetype the persona was sampled from | `P166` |
| `group` | Roster group (A–T) | `S` |
| `stance` | `target`, `reviewer`, `persuade` (resists, must be answered) or `guard` (misuses; scored as risk) | `persuade` |
| `likely_issues` | Issue codes the archetype is known to hit (from the roster) | `["K24", "K7"]` |
| `context.hearing` / `vision` / `network` / `browser` | Facts copied from the archetype: `low`, `cvd`, `offline` / `slow`, `old` | `"network": "offline"` |

Issues are never written by hand per persona: `scripts/score.py` derives them from the measured data, the persona's context and the archetype's `likely_issues` (see `issues.md`). Which archetypes take part at all is decided first, from the app profile (`app_profile.md`).

## Edge personas to write by hand

The generator samples the middle. Add these by hand when they apply:

- first-time user with no files of their own (needs examples)
- expert who skips every hint and goes straight to the numbers
- reviewer who only reads an export or a screenshot, never the app
- engineer who reads the UI in a second language, with and without machine translation
- German-locale user who types decimals with a comma (`1,5`)
- keyboard-only, screen-reader, 200 % zoom, colour-vision-deficient users
- someone on a phone or a 1366 × 768 laptop
- someone interrupted halfway (closes the tab, comes back next day)
- someone who runs a long computation and needs to stop it
- auditor who asks where every number comes from
- by product type: see `domains.md`
- people who resist, criticise or misuse the product: groups S and T of the roster (`resistance.md`)

## Expectations

Write expectations as checks a script can run: text or keys that must appear, text that must not appear, a result reachable within N steps or T seconds, no page error, no horizontal overflow. Name the source or rule of each expectation. Ask for the correct value, not only for a result, and prove it with a control run (`verification.md`). When a check fails, decide whether the product or the expectation is wrong, and record the decision.

## Adapter markers

Expectations name markers; the adapter emits them. A marker means one observable fact on the screen the persona is on, found by selector, never by searching the whole page for a word (a help link or a badge can contain the same word; see `pitfalls.md`). The demo adapter emits:

| Marker | Fact |
|---|---|
| `[result]`, `[error]` | Result element and its kind |
| `[value-ok]` | Shown value matches the reference calculation |
| `[source]` | A source note sits with the result (K13) |
| `[formula]` | The equation itself is shown with the result |

Personas exported from persona-builder carry one check per goal (`goals[].check`); each check must be a marker your adapter can emit, or the goal is never tested.

Declare what the adapter can return in a module-level list, `MARKERS = ["[result]", "[error]", ...]`. The run report then lists, under "Expectation markers never returned", every marker named in an expectation that no run returned: outside `MARKERS` it is untestable (a `must` fails every run, a `must_not` passes every run untested); without `MARKERS`, a `must_not` that never appeared is flagged so that someone checks once, with a deliberate bad input, that it can appear.
