# Issue codes and how they are measured

`scripts/score.py` turns measured data into issues and assigns each issue to the personas it affects. Score of an issue = sum of the weights of affected personas (a persona-weighted priority, after Pruitt & Grudin 2003). Thresholds are **assumptions**; change them in the spec (`score.thresholds`).

A persona is affected when the rule in the last column holds **or** its roster archetype lists the code in `likely_issues`. Scores are split into **use** (people served, reviewers, people to persuade) and **risk** (`guard` personas from group T who would exploit the issue; `references/resistance.md`). In `facts.json`, `"hit": false` records a hand check that found no problem; it removes an automatic finding and lists the code as passed; `"not_shown"` says what that check leaves open. Codes neither found nor passed are listed as not checked (`verification.md`).

| Code | Issue | Measured by (`ux_scan.py` field) | Default threshold (assumption) | Affects |
|---|---|---|---|---|
| K1 | Screen is empty without the user's own data | `nearly_empty` | any screen | `has_data: false`, novices, UX roles |
| K2 | Work is silently lost on close or reload | static check `--grep beforeunload/autosave` | no warning where work exists | everyone with long tasks |
| K3 | Disabled steps or buttons give no reason | `disabled_no_why` | > 0 | novices, tool_familiarity < 0 |
| K4 | Help only on hover (`title`) | `title_only` | > 3 per screen | `touch`, `keyboard`, `screen_reader`, phone |
| K5 | Too many fields or buttons in one view | `inputs`, `buttons` | > 15 inputs or > 20 buttons | novices, laptop/phone |
| K6 | Too many tabs or steps | `tabs`, `steps` | > 6 | novices, small screens |
| K7 | Verbs for the same action vary | static term count `--terms` | > 1 verb per action | everyone (weight halved for experts) |
| K8 | Terms vary or abbreviations unexplained | `abbr` (an abbreviation counts as explained when an expansion in brackets follows it once on the screen), static term count | > 5 unexplained abbreviations | novices, `l2`, `translate`, peripheral roles |
| K9 | Sentences too long | `over_long` share | > 10 % of sentences | `l2`, `translate`, novices, low read_share |
| K10 | Jargon or katakana-only part names | `kata` (ja) | > 0.4 | `l2`, novices |
| K11 | Hand-offs between tools unclear | manual or `run_tasks.py` steps | task needs > max_steps | intermediate+ in stage 4–5 |
| K12 | Exports and charts lose assumptions or sources | manual check of exports | missing version / assumptions | auditors, reviewers, peripheral roles |
| K13 | Unclear how far a result can be trusted | `badges` vs result headings | results without a source note | experts, auditors, stage 5 |
| K14 | Long computation cannot be stopped or shows no progress | manual / `run_tasks.py` timing | > 10 s without stop and progress | analysts, everyone with patience < duration |
| K15 | Keyboard focus invisible | `focus_lost` (outline removed with no replacement) | > 0 | `keyboard`, `screen_reader` |
| K16 | Delete or remove cannot be undone | static count of remove buttons vs undo | no undo | everyone (weight halved for novices who avoid deleting) |
| K17 | Layout breaks with long words (German) or 200 % zoom | `overflow_x`, `clipped` | > 0 | `de`, `zoom200`, phone |
| K18 | Decimal comma rejected or misread | `run_tasks.py` with `1,5` in `de` | wrong value or error | `de` locale users |
| K19 | Unclear where data goes and who can see it | `ext_hosts` (outside hosts contacted); facts for sharing and access | any outside host, or no statement | governance (N, O), guard personas, offline users |
| K20 | Breaks offline or in old browsers | `ext_hosts` of type script / stylesheet / font / fetch; facts from a run with the network cut | any needed outside resource | `network` offline or slow, `browser` old |
| K21 | Results cannot be reproduced from what is saved | facts / `run_tasks.py` (re-run from a saved result) | version, inputs or settings missing | experts, students and professors (K, L), governance, power motive |
| K22 | No machine-readable export or scripted path | `downloads` (export controls) on all screens; facts | none found | IT and data (M) |
| K23 | Information only by sound or only by colour | `media_no_text` (audio / video without captions); facts for colour-only legends | > 0 | `hearing` low, `vision` cvd, screen reader |
| K24 | No mapping from the old way (tool, sheet, vendor) | facts / `run_tasks.py` (same example in old and new tool) | different answer or no mapping | mid-career hires (I), legacy comparers, threatened departments |
| K25 | Critique cannot be answered from the product | facts: validation, limits, known differences, a place to object | any missing | critics, outside critics, experts with power motive, professors |
| K26 | Misuse and out-of-range input not guarded | `run_tasks.py` with out-of-range or nonsense values; facts for edit logs | accepted silently | guard personas, novices |
| K27 | Contributing back is costly or invisible | facts: steps to contribute to a shared library, credit shown | > 3 steps or no credit | free riders, suckers, loafers, know-how holders, conditional cooperators |

Always also report what passed (zero counts), so the next round can show what improved.
