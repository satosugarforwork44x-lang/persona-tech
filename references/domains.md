# Starter sets by product type

Starting points, not answers. **Roles and shares are examples (assumptions)**: replace them with your own sources. Each set has a spec in `examples/presets/`. Answer the app profile first (`app_profile.md`): it decides which roster groups apply; the presets below then give tasks and expectations for the product type.

| Product type | Main layers | Most important edge personas | Issues to watch |
|---|---|---|---|
| Simulation / CAE tool | expertise, stage 4–5, patience | expert comparing with own FE tool, novice with no input files, auditor | K1, K13, K14, K6 |
| Engineering calculator | stage 3 and 6, language | German decimal comma, phone user on the shop floor, reviewer of a screenshot | K18, K17, K9 |
| Measurement analysis | data at hand, export | technician who loads files only, reviewer of the export, instrument specialist | K1, K12, K11 |
| File converter / importer | data formats, errors | wrong file, huge file, unknown encoding, second-language reader of error messages | K3, K8, K9 |
| Dashboard / monitoring | reading speed, colour | colour-vision-deficient user, manager reading on a phone, night shift | K4, K12, K17 |
| Technical documentation site | read share, entry point, language | arrives by search on a deep page, reads 20 %, machine translation | K8, K9, K10 |
| Internal workflow (approval, BOM, change) | roles, hand-offs | approver who opens once a month, interrupted editor, auditor | K2, K11, K16 |
| Lab / test planning app | stage 3, fixtures, safety | new test engineer, standard-driven reviewer, keyboard-only user | K5, K3, K15 |

## Simulation / CAE tool

- Every result needs a visible note of its basis (published model, standard, internal formula, approximation, unconfirmed value) — K13.
- Provide example inputs so people without files can try (K1); keep stop and progress for long jobs (K14).
- Experts compare with their own tools: give enough detail (mesh size, model, assumptions) to compare.

## Engineering calculator

- Test `de-DE` decimal input and German labels at phone width (K17, K18).
- Show units on every field and result; keep the formula reachable.

## Measurement analysis

- People mostly arrive with files; test wrong, partial and unusual files and the messages they get.
- Exports must carry version, settings and assumptions (K12).

## Dashboard / monitoring

- Never colour alone; test with a colour-vision filter and at 200 % zoom.
- A manager on a phone must find the one number that matters on the first screen.

## Technical documentation site

- Most visitors read about a fifth of a page (Nielsen 2008). Put the answer and the term definitions near the top.

## Internal workflow

- Test interruption and return (K2), and what an approver who opens the tool rarely understands without training.
