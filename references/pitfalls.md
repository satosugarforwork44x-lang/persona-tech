# Pitfalls

| Pitfall | What happens | Fix |
|---|---|---|
| Headless browser locale | Headless Chromium is `en-US`; a product that follows `navigator.language` renders English. | Open pages with an explicit locale for each of `ja-JP`, `en-US`, `de-DE`. |
| Decimal comma | Tests type `1.5` only; German users type `1,5` and get a wrong value or an error. | Run number tasks in `de-DE` with a comma (K18). |
| Only the first tab is measured | Hidden tabs and results after a computation are never counted. | Click through tabs (`--tabs`) and script the computation in routes or the adapter. |
| Real data in tests | Internal measurements or customer files end up in screenshots and reports. | Use example data the product ships or synthetic data; never publish screenshots of real data. |
| Personas from real colleagues | A persona copied from a colleague leaks identity and biases the test. | Archetypes only; no names, sites, part numbers or customers. |
| LLM personas as data | Generated text looks plausible and is taken as evidence. | Draft with an LLM, then tie each attribute to a source or mark it as an assumption (White et al. 2023). |
| Loosening expectations | A failing check is "fixed" by weakening it. | Decide whether the product or the expectation is wrong; write it down. |
| Score without data | Issues are listed from persona opinions only. | Every issue must point to a measured number (Matthews et al. 2012). |
| One width, one language | Layout works in English on a desktop, breaks in German on a laptop. | Run 1366 / 1440 and 390 px, and all three languages. |
| Long computations time out | A test waits on a minute-long job and the runner gives up. | Use small example models, run long tasks alone, report timing separately. |
| Counting text inside charts | Axis labels and legends inflate sentence counts. | Count prose (`p`, `li`, `dd`, field hints) only; measure charts separately. |
| Treating weights as truth | Scores look precise. | Show the sensitivity check; weights are assumptions. |
| Using the whole roster | 188 archetypes for an eight-person tool bury the real problems under irrelevant ones. | Answer the app profile first; review only the selected archetypes (`app_profile.md`). |
| Silent defaults in the profile | An unanswered question quietly includes or excludes groups. | Unanswered keys never match; the report lists what answering would add. |
| Resistance personas as labels | "P167 is like our section head" turns a test fixture into a judgement of a person. | Never map S and T personas to real people; they describe situations (`resistance.md`). |
| Dismissing critics | Objections from a critic persona are filed as noise. | Treat each objection as a test case; dissent often aims to improve the group (Jetten & Hornsey 2014). |
| Loose markers pass falsely | Matching a word such as "formula" anywhere in the page body also matches a help link ("Terms and formula") or a source badge ("Published formula"); a goal "the formula is shown with the result" passed in every run although the equation was only on the help page. | Read markers from the result view by selector and test for the fact itself (the equation text). See "Adapter markers" in `persona_schema.md`. |
| Green checks that cannot fail | "126/126 passed" is taken as proof, but some runs only ask whether a result appears. | Run `run_tasks.py --control`; strengthen every expectation that still passes (`verification.md`). |
| Unchecked reads as fine | A code missing from the issue list is taken as "no problem". | Report the "Not checked" list of `score.py`. |
| Prediction added afterwards | Guesses are written once the results are known and all come true. | Write them before measuring, or leave the list empty. |
