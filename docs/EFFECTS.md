# Effects / 効果

Measured on 2027-01-01 with Python 3.13. Numbers change when the skill or the measured repositories change; rerun the commands below before quoting them.

2027-01-01 に測定。スキルや測った対象が変われば数字も変わるので、引用する前に下のコマンドで測り直してください。

## 1. People chosen / 選ばれる人数

`scripts/profile_app.py` on the bundled profiles, run twice each (188 archetypes in `examples/roster.json`):

| Profile | Chosen | Same result twice |
|---|---:|---|
| `examples/profiles/designers_only.json` | 51 | yes |
| `examples/profiles/university_lab.json` | 95 | yes |
| `examples/profiles/demo_calculator.json` | 99 | yes |
| `examples/profiles/customer_saas.json` | 133 | yes |

## 2. Tokens: source vs. scan / ソースと測定結果

`scripts/ux_scan.py` on the open-source game 2048 (gabrielecirulli/2048, opened as a local file, en-US, `--selector body`):

| App | Source (.html .js .css .scss, chars) | Scan (chars) | Ratio | Same result twice |
|---|---:|---:|---:|---|
| 2048 | 61,277 | 1,515 | 2.5% | yes |

2048 is a small app and not a technical tool; it was used because it is public and well known. Claude still reads `SKILL.md` and the screens it needs to confirm a finding.

## Reproduce / 再現

```bash
python3 scripts/profile_app.py examples/profiles/customer_saas.json -o a.json
python3 scripts/profile_app.py examples/profiles/customer_saas.json -o b.json && cmp a.json b.json
git clone --depth 1 https://github.com/gabrielecirulli/2048 /tmp/2048
python3 scripts/ux_scan.py --base "file:///tmp/2048/index.html" --routes "" --locale en-US --selector body -o scan.json && wc -c scan.json
```
