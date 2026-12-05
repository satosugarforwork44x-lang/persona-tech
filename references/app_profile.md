# App profile: decide who applies before you build personas

The roster has 188 archetypes because technical tools differ: one is used only by eight designers on offline PCs, another by customers, suppliers and auditors in three languages. Reviewing the first with professors and data engineers wastes effort and drowns the real problems; reviewing the second without them misses them. So the first step is a short **app profile**, answered by the product owner, and `scripts/profile_app.py` picks the archetypes that fit.

```bash
python3 scripts/profile_app.py --questions --lang ja          # the questions (ja / en / de)
python3 scripts/profile_app.py --template -o profile.json      # blank profile
python3 scripts/profile_app.py profile.json --from-scan scan.json \
    -o selection.json --md SELECTION.md --spec spec.json        # selection, report, spec skeleton
python3 scripts/make_personas.py spec.json -o personas.json     # then add tasks and expectations
```

## Questions

| Key | 日本語 | English | Deutsch | Values |
|---|---|---|---|---|
| `audience` | 誰が使いますか（複数可） | Who uses it? | Wer nutzt es? | design, analysis, test_quality, materials, electrical_software, management, ux_team, manufacturing, customers, suppliers, academia, public |
| `product` | 製品の種類 | Kind of product | Art des Produkts | cae_simulation, calculator, measurement, converter, dashboard, docs_site, workflow, lab_planning |
| `fields` | 使う分野の知識 | Fields of knowledge | Fachgebiete | mechanics, acoustics, electromagnetics, electrical, chemistry, biology, statistics, numerics, computing |
| `data` | いちばん厳しいデータの区分 | Most sensitive data | Sensibelste Daten | public, internal, confidential, personal |
| `deploy` | 配り方 | Delivery | Bereitstellung | single_file, desktop, intranet, saas |
| `network` | 使う場所の網 | Network | Netzwerk | online, restricted, offline |
| `locales` | 画面の言語 | UI languages | Sprachen | ja, en, de |
| `devices` | 端末 | Devices | Geräte | desktop, laptop, tablet, phone, shopfloor |
| `replaces` | 置き換えるもの | What it replaces | Was es ersetzt | none, spreadsheet, legacy_system, other_vendor, manual |
| `adoption` | 任意か決まりか | Voluntary or mandated | Freiwillig oder Pflicht | voluntary, mandated |
| `shared` | 結果やライブラリを共有・再利用するか | Results or libraries shared and reused | Ergebnisse oder Bibliotheken geteilt | true / false |
| `outputs_external` | 結果が社外・審査・監査に出るか | Results go to customers, reviews, audits | Ergebnisse gehen an Kunden, Reviews, Audits | true / false |
| `automation` | 連携・一括処理が要るか | Batch or integration needed | Stapelverarbeitung oder Anbindung | true / false |
| `regulated` | 関わる規制 | Regulations | Vorschriften | functional_safety, chemicals, export, quality_mgmt, privacy, ip |
| `long_compute` | 10 秒を超える計算 | Computations over 10 s | Berechnungen über 10 s | true / false |
| `file_input` | 利用者のファイルを読むか | Reads the user's files | Liest Dateien der Nutzer | true / false |
| `media` | 音や色だけで伝える情報 | Information by sound or colour | Information über Ton oder Farbe | sound, color_coded |
| `ai_use_likely` | 利用者が AI に貼り付けそうか | Users likely to paste into AI | Nutzer kopieren wahrscheinlich in KI | true / false |
| `team_size` | 使う人のおおよその数 | Rough number of users | Ungefähre Zahl der Nutzer | number |
| `hiring` | 新しく加わる人 | Who joins | Wer kommt neu dazu | mid_career, students |
| `review` | 追加で見る目 | Extra review lenses | Zusätzliche Perspektiven | ux, governance |

`include` and `exclude` (lists of roster ids) override the rules. `users` is accepted as another name for `audience`. Unanswered keys never match: the report lists the archetypes they would add, so the owner sees the cost of not answering. `--from-scan` suggests answers (languages, sound, file inputs, outside hosts, missing export control) and prints them; it never applies them.

## Rules (assumptions)

Each group or archetype carries `applies`: OR'd clauses, each clause ANDs its keys (`examples/roster.json`). A list value matches if any element matches; `min_team_size` compares numbers; `multi_audience` is true when `audience` has more than one entry. Group rules, overridden by an archetype's own rule where one is given:

| Group | Applies when | Notes |
|---|---|---|
| A–F (design, analysis, test, materials, electrical, management) | the matching `audience` | the main users |
| G UX, UI, accessibility | `audience` has ux_team, or `review` has ux | reviewers |
| H Edge contexts | always; some only with `devices`, `locales`, `outputs_external`, `data`, `hiring` | |
| I Mid-career hires | `hiring` has mid_career | |
| J Domain experts | `audience` has academia; each expert also by `fields` | reviewers of correctness |
| K Students | `audience` has academia, or `hiring` has students | |
| L Professors and researchers | `audience` has academia | |
| M IT, data and compute | `automation`; some by `deploy`, `long_compute`, `product` | |
| N Governance | `data` is internal or stricter, or `review` has governance; some need `shared`, `regulated`, `deploy` | reviewers |
| O Regulation, safety, IP | the matching `regulated` | reviewers |
| P Manufacturing | `audience` has manufacturing, or `devices` has shopfloor | |
| Q Customers and suppliers | `outputs_external`, or `audience` has customers or suppliers | |
| R Work situation, body, environment | always (body and senses); work setting by `deploy`, `network`, `devices` | |
| S Reactions and resistance | always for critics and individualists; others by `replaces`, `adoption`, `shared`, `outputs_external` | `references/resistance.md` |
| T Misuse | always for accidental overwrite; others by `outputs_external`, `regulated`, `product`, `data`, `ai_use_likely`, `file_input` | `references/resistance.md` |

Body and senses (R, and colour vision, presbyopia and second language in H) always apply: any small team can include someone hard of hearing or with a wrist injury. Change the rules in the roster when your own data says otherwise, and write down why.

## What the example profiles select

| Profile (`examples/profiles/`) | Selected | Notes |
|---|---|---|
| `designers_only.json` — 8 designers, confidential, one HTML file, restricted network, replaces a spreadsheet | 51 | design, edge, body, offline and old-browser contexts, two domain experts, legacy comparer and know-how holder; no customers, students, governance boards |
| `university_lab.json` — analysts, students and professors, papers, partner institutes | 95 | adds students, professors, IT, reproducibility reviewers |
| `demo_calculator.json` — the demo in `examples/demo/` | 99 | design and analysis users, mid-career hires, customer engineers |
| `customer_saas.json` — customers and suppliers, personal data, mandated, regulated | 133 | almost everything, including governance, misuse and the threatened department |

The selection is a starting set of archetypes, not a headcount. `make_personas.py` then samples task personas from them with the weights as shares.
