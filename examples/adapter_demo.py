"""Adapter for the demo beam calculator (examples/demo/index.html).

Does the persona's tasks the way this persona would: finds the tool from the home page,
types its own values (German users type a decimal comma) or uses the example when it has
no data, calculates and reads the result. Returns language-neutral keys such as
"[result] [value-ok]" so expectations work in every language.

Markers (read from the result view only, by selector, never from the whole page):
  [result] / [error]  the result element and its kind (#result data-k)
  [value-ok]          the shown value matches the formula within 1e-3
  [source]            a source note sits with the result (.src badge, K13)
  [formula]           the equation itself is shown with the result (not only on the help page)
The demo shows a source badge but not the equation next to the result, so [formula] is
absent on purpose: an expectation that needs it fails, and a person decides whether the
product or the expectation is wrong (references/pitfalls.md).
"""

MARKERS = ["[result]", "[error]", "[value-ok]", "[source]", "[formula]"]  # what this adapter can return; run_tasks flags expectation markers outside it

LOCALE = {"ja": "ja-JP", "en": "en-US", "de": "de-DE"}
OWN = {"L": "250", "F": "40.5", "E": "70", "I": "12000"}       # someone's own beam (synthetic)
EXAMPLE = {"L": 200, "F": 50, "E": 210, "I": 8000}


def expected(v: dict) -> float:
    return v["F"] * v["L"] ** 3 / (3 * v["E"] * 1000 * v["I"])


async def setup(page, persona, base):
    await page.goto(base)
    await page.evaluate("localStorage.clear()")
    await page.reload()   # hash routes keep in-memory state between personas


FAULTS = ["wrong formula"]


async def sabotage(page, persona, base, fault):
    """For run_tasks.py --control: a plausible wrong result (L squared instead of cubed), in this page only."""
    await page.evaluate("""() => { compute = () => { const v = ['L', 'F', 'E', 'I'].map(k => num(S.v[k]));
        S.out = { d: v[1] * v[0] ** 2 / (3 * v[2] * 1000 * v[3]) }; S.tab = 'out'; }; }""")


async def run(page, persona, base):
    steps, keys = 0, []
    if "find_tool" in persona.get("tasks", []):
        await page.click('a[data-goal="calc"]'); steps += 1
    else:
        await page.goto(base + "calc")
    if persona.get("has_data"):
        comma = persona.get("context", {}).get("lang") == "de"
        for k, v in OWN.items():
            await page.fill(f'input[data-k="{k}"]', v.replace(".", ",") if comma else v); steps += 1
        vals = {k: float(v) for k, v in OWN.items()}
    else:
        await page.click("#example"); steps += 1
        vals = EXAMPLE
    await page.click("#run"); steps += 1
    el = await page.query_selector("#result")
    if el:
        k = await el.get_attribute("data-k")
        keys.append(f"[{k}]")
        got = await el.get_attribute("data-v")
        if got and abs(float(got) - expected(vals)) < 1e-3:
            keys.append("[value-ok]")
        view = await page.query_selector("#view")
        if view and await view.query_selector(".src"):
            keys.append("[source]")
        if view and "δ =" in (await view.inner_text()):
            keys.append("[formula]")
    issue = None if "[value-ok]" in keys else ("K18" if persona.get("context", {}).get("lang") == "de" and persona.get("has_data") else None)
    return {"text": " ".join(keys), "steps": steps, "issue": issue}
