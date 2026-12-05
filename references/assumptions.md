# Assumptions and sources

`scripts/score.py` writes this table at the top of every report. Change values in the spec; never delete the "status" column.

| Assumption | Default | Source / status |
|---|---|---|
| Reading speed (Japanese) | 300–1,200 chars/min, mode 653 | Kobayashi & Kawashima 2018 (200 university students) |
| Reading speed (English) | 200–400 words/min, mode 238 | Brysbaert 2019 — not in the attached sources; check |
| Reading speed (German) | as English, words/min | assumption |
| Share of a page actually read | 20 % typical, at most 28 % | Nielsen 2008 (45,237 page views) |
| Readability (English) | Flesch Reading Ease | Flesch 1948 |
| Readability (German) | Amstad adaptation | Amstad 1978 — not in the attached sources; check |
| Readability (Japanese) | sentence ≤ 60 characters | assumption |
| German text expansion | +30 % vs English | assumption |
| Second-language reading | speed × 0.6, read share × 0.8 | assumption |
| Machine translation | speed × 0.5, read share × 0.7 | assumption |
| Weights | primary 3, secondary 2, peripheral 1 | assumption (persona-weighted priority after Pruitt & Grudin 2003) |
| Issue thresholds | see `issues.md` | assumption |
| Long computation | > 10 s needs progress and stop | assumption |

## How to report

- Put the table first. Say "estimate, not measurement" for scores.
- Compare designs with the same assumptions; differences are more trustworthy than absolute scores.
- Sensitivity: change the weights (e.g. all 1) and the thresholds by ± 30 % and show whether the top five issues change.
