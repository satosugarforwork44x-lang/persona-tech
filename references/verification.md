# Verification: what the review itself did not check

A persona review produces a neat report quickly, and neat reports get waved through. These steps keep the owner's judgement in the loop. The idea of moving from delegating to surrendering judgement follows Osmani (2026), who takes the term "cognitive surrender" from Shaw & Nave; applying it to persona reviews is this skill's own adaptation, not a tested method.

## When to do how much

| Situation | Do |
|---|---|
| Quick look at one screen, cheap to undo | "Not checked" list and decisions |
| Normal review | also predictions, control run, three spot checks |
| Results feed a safety, cost or release decision, or the calculation changed | also counter-check of every top issue, and a real user or expert |

## 1. Predict before measuring

The owner and the reviewer each name the issues they expect, with a reason. Afterwards the report compares them with the outcome. Issues nobody predicted are the most useful part of the report. A prediction written after seeing the results is worthless; leave the list empty instead.

## 2. Break the product on purpose (control run)

`run_tasks.py --control` calls `sabotage(page, persona, base, fault)` in your adapter, once per name in `FAULTS`, and reports runs that pass under every fault.

- Break it **plausibly**: a wrong exponent, a unit off by 1000, a stale value. A crash proves nothing.
- Change only the test page (`page.evaluate`, `page.route`), never the product's files or a live server's data.
- A run that still passes has a blind expectation, usually "a result appears" instead of "the correct result appears".
- One fault tests one thing. Say in the report which faults you used.

In this skill's own demo, 126 of 126 runs passed, but 26 of them also passed with a wrong formula, because they only asked for a result. Their expectations now ask for the correct value.

## 3. Read what a pass does not show

`score.py` prints this for every pass and lists codes that were neither found nor passed. In `facts.json`, add `"not_shown"` to a hand check to say what it leaves open.

## 4. Doubt the top issues

For each of the top three: what would have to be true for this to be wrong? Then look. Typical answers: the scan counted hidden elements; the screen was not yet loaded; the affected role is not really a user; the threshold decides it.

## 5. Spot checks

Repeat at least three claims by hand on the product, including one that passed. Open the raw output (`scan.json`, `runs.json`) before the summary. When a step used another agent or an earlier summary, go back to the original.

## 6. Decisions made for the owner

List what you chose without asking: roles and weights, screens and languages left out, thresholds, unanswered profile questions, which of two conflicting requirements won. The script adds changed thresholds and automatic findings overruled by hand.

## review.json

```json
{
 "predictions": [{"code": "K2", "by": "owner", "why": "there is no save button"}],
 "decisions": [{"what": "…", "instead_of": "…", "if_wrong": "…", "confirmed": false}],
 "spot_checks": [{"claim": "…", "how": "…", "seen": "…", "agrees": true}]
}
```

`confirmed` is true only after the owner said so. `agrees` is true or false only after the check was done; otherwise `null`.

## Limits

The same reviewer may write the test, the sabotage and the spot check, and repeat one misunderstanding in all three. Only an independent person or a real user breaks that loop.
