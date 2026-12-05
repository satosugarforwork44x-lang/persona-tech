# Language: Japanese, English, German

Technical tools are often used across Japan, English-speaking sites and German customers. Test each language on purpose; do not assume a translation behaves like the original.

| Topic | Japanese (`ja`) | English (`en`) | German (`de`) |
|---|---|---|---|
| Reading speed | 300–1,200 chars/min, mode 653 (Kobayashi & Kawashima 2018) | 200–400 words/min, mode 238 (Brysbaert 2019; not in the attached sources — check) | assumption: same range as English in words/min; check with your own data |
| Readability measure | sentence length in characters; target ≤ 60 (assumption) | Flesch Reading Ease (Flesch 1948) | Amstad's adaptation of Flesch (Amstad 1978; not in the attached sources — check) |
| Typical failure | long noun chains, katakana-only terms, mixed `ja`/`en` symbols | abbreviations without expansion | long compound words break buttons, tabs and table headers |
| Text length vs English | often shorter in characters, wider glyphs | — | often longer (assumption: plan for +30 %) |
| Numbers | `1.5`, thousands `1,500` | `1.5`, `1,500` | **decimal comma `1,5`**, thousands `1.500` or thin space |
| Units | SI; full-width spaces sometimes typed | SI or imperial | SI; space between number and unit |
| Terms | first use "日本語（English）" | expand abbreviations once | keep the German standard term; do not invent compounds |

## Rules

- Create browser pages with an explicit locale (`ja-JP`, `en-US`, `de-DE`); headless Chromium is `en-US` otherwise.
- Test number input in `de-DE` with `1,5`: the product must read 1.5 or say clearly that it expects a point (K18).
- Test layout in German at the narrowest supported width: no clipped labels, no horizontal scroll (K17).
- Second-language and machine-translation readers read slower and less (assumptions: speed × 0.6 / 0.5, read share × 0.8 / 0.7). Short sentences and consistent terms help them most (K8, K9).
- Keep one term per concept across languages; a glossary with `ja` / `en` / `de` columns is cheap and catches drift.
