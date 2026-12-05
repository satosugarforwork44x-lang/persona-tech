"""Adapter for the demo beam calculator (examples/demo/index.html).

Does the persona's tasks the way this persona would: finds the tool from the home page,
types its own values (German users type a decimal comma) or uses the example when it has
no data, calculates and reads the result. Returns language-neutral keys such as
"[result] [value-ok]" so expectations work in every language.
"""
LOCALE = {"ja": "ja-JP", "en": "en-US", "de": "de-DE"}
OWN = {"L": "250", "F": "40.5", "E": "70", "I": "12000"}       # someone's own beam (synthetic)
EXAMPLE = {"L": 200, "F": 50, "E": 210, "I": 8000}


def expected(v: dict) -> float:
    return v["F"] * v["L"] ** 3 / (3 * v["E"] * 1000 * v["I"])


async def setup(page, persona, base):
    await page.goto(base)
    await page.evaluate("localStorage.clear()")
    await page.reload()   # hash routes keep in-memory state between personas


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
    issue = None if "[value-ok]" in keys else ("K18" if persona.get("context", {}).get("lang") == "de" and persona.get("has_data") else None)
    return {"text": " ".join(keys), "steps": steps, "issue": issue}
