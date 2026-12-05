#!/usr/bin/env python3
"""Count usability facts on the screens of a running technical site or app (Playwright).

Usage:
    python3 ux_scan.py --base "https://app/#/" --routes "" calc help \
        --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json
    python3 ux_scan.py --base URL --routes-file routes.json ...

routes.json: a list of strings (appended to --base) or objects
    {"name": "calc-result", "path": "calc", "click": ["#tab-result"], "results": true}
("results": true marks screens that show results; K13 checks those for a source note.)
For each locale, width and route (and each tab, with --tabs) it records counts that
scripts/score.py turns into issues (references/issues.md): inputs, buttons, tabs, disabled
buttons without a reason, hover-only help, prose sentences and their length, katakana share,
unexplained abbreviations, nearly empty screens, horizontal overflow, clipped labels,
invisible keyboard focus, audio/video without captions (K23), file inputs, export controls,
and every outside host the page contacts (K19, K20; ext_hosts per screen).
Requires: pip install playwright && playwright install chromium
"""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
from urllib.parse import urlparse

MEASURE = r"""([sel, prose, tabsSel, badgeSel, glossary]) => {
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const root = document.querySelector(sel) || document.body;
  const txt = e => (e.innerText || e.textContent || '').trim();
  const leaf = [...root.querySelectorAll('p,li,dd,td,th,label,span,button,a,h1,h2,h3,h4')].filter(e => vis(e) && e.childElementCount === 0 && txt(e));
  const inputs = [...root.querySelectorAll('input:not([type=hidden]):not([type=file]),select,textarea')].filter(vis);
  const named = i => i.getAttribute('aria-label') || i.getAttribute('aria-labelledby') || (i.labels && i.labels[0] && txt(i.labels[0])) || i.title;
  const buttons = [...root.querySelectorAll('button,[role=button]')].filter(vis);
  const disabled = buttons.filter(b => b.disabled || b.getAttribute('aria-disabled') === 'true');
  const why = b => b.title || b.getAttribute('aria-describedby') || (b.nextElementSibling && b.nextElementSibling.matches('.why,.hint,[data-why]'));
  const text = [...root.querySelectorAll(prose)].filter(vis).map(txt).join('\n');
  const isJa = /[぀-ヿ]/.test(text);
  const sents = isJa ? text.split(/[。\n]/).map(s => s.trim()).filter(s => /[぀-ヿ一-鿿]/.test(s) && s.length >= 4)
                     : text.split(/(?<=[.!?])\s+|\n/).map(s => s.trim()).filter(s => s.split(/\s+/).length >= 3);
  const len = sents.map(s => isJa ? s.length : s.split(/\s+/).length);
  const all = sents.join('');
  const jp = (all.match(/[぀-ヿ一-鿿]/g) || []).length, kata = (all.match(/[゠-ヿ]/g) || []).length;
  const gl = new Set(glossary.map(g => g.toUpperCase()));
  // explained on this screen: written once as "ABBR (…)" or "ABBR（…）" (an expansion in brackets right after it)
  const explained = (a) => new RegExp(`\\b${a}\\s?[（(]`).test(all);
  const abbr = [...new Set(all.match(/\b[A-Z][A-Z0-9_]{1,6}\b/g) || [])].filter(a => !gl.has(a) && !explained(a));
  const clipped = [...root.querySelectorAll('button,label,th,[role=tab],a')].filter(e => vis(e) && e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible').length;
  const lim = isJa ? [60, 100] : [25, 40];
  return {
    inputs: inputs.length, unnamed_inputs: inputs.filter(i => !named(i)).length,
    buttons: buttons.length, disabled: disabled.length, disabled_no_why: disabled.filter(b => !why(b)).length,
    tabs: [...root.querySelectorAll(tabsSel)].filter(vis).length,
    tiny_text: leaf.filter(e => parseFloat(getComputedStyle(e).fontSize) < 11).length,
    title_only: [...root.querySelectorAll('[title]')].filter(e => vis(e) && !e.matches('abbr') && e.title.trim() && e.title.trim() !== (e.getAttribute('aria-label') || txt(e)).trim()).length,
    overflow_x: document.documentElement.scrollWidth > innerWidth + 1 ? 1 : 0, clipped,
    sentences: len.length, unit: isJa ? 'chars' : 'words',
    avg_len: len.length ? +(len.reduce((a, b) => a + b, 0) / len.length).toFixed(1) : 0,
    over_long: len.filter(n => n > lim[0]).length, over_very_long: len.filter(n => n > lim[1]).length,
    kata: jp ? +(kata / jp).toFixed(2) : null, abbr: abbr.slice(0, 40),
    badges: badgeSel ? root.querySelectorAll(badgeSel).length : null,
    nearly_empty: txt(root).replace(/\s+/g, '').length < 80 && !root.querySelector('canvas,svg,table,img'),
    media: root.querySelectorAll('audio,video').length,
    media_no_text: [...root.querySelectorAll('audio,video')].filter(m => !m.querySelector('track[kind=captions],track[kind=subtitles],track[kind=descriptions]') && !m.getAttribute('aria-describedby')).length,
    file_inputs: root.querySelectorAll('input[type=file]').length,
    downloads: [...root.querySelectorAll('a[download],button,a')].filter(e => vis(e) && (e.hasAttribute('download') || /export|download|csv|json|書き出|ダウンロード|保存|exportieren|herunterladen/i.test(txt(e)))).length,
  };
}"""

FOCUS_ONE = r"""(sel) => {
  const e = document.activeElement, root = document.querySelector(sel) || document.body;
  if (!e || e === document.body || !root.contains(e)) return null;
  const s = getComputedStyle(e);
  return s.outlineStyle !== 'none' || (s.boxShadow && s.boxShadow !== 'none') ? 0 : 1;
}"""


async def focus_lost(page, sel: str, n: int = 25) -> int:
    """Press Tab like a keyboard user and count focused elements with no visible focus (K15)."""
    await page.evaluate("document.activeElement && document.activeElement.blur && document.activeElement.blur()")
    lost = 0
    for _ in range(n):
        await page.keyboard.press("Tab")
        v = await page.evaluate(FOCUS_ONE, sel)
        lost += v or 0
    return lost



async def scan(base: str, routes: list, locales: list[str], widths: list[int], sel: str, prose: str,
               tabs_sel: str, badge_sel: str, glossary: list[str], with_tabs: bool, exe: str | None) -> dict:
    from playwright.async_api import async_playwright
    out: dict = {"base": base, "selector": sel, "screens": {}}
    async with async_playwright() as p:
        browser = await p.chromium.launch(**({"executable_path": exe} if exe else {}))
        for loc in locales:
            for w in widths:
                # Explicit locale: headless Chromium is en-US otherwise (references/pitfalls.md).
                page = await browser.new_page(locale=loc, viewport={"width": w, "height": 844 if w < 700 else 900})
                errors: list[str] = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                ext: set[str] = set()
                own = urlparse(base).netloc

                def on_req(req, ext=ext, own=own):
                    u = urlparse(req.url)
                    if u.scheme in ("http", "https", "ws", "wss") and u.netloc and u.netloc != own:
                        ext.add(f"{u.netloc} ({req.resource_type})")
                page.on("request", on_req)
                for r in routes:
                    r = {"name": r or "home", "path": r} if isinstance(r, str) else r
                    await page.goto(base + r.get("path", ""))
                    await page.reload()   # hash routes keep in-memory state; start each route clean
                    await page.wait_for_timeout(150)
                    for c in r.get("click", []):
                        await page.click(c, timeout=5000)
                        await page.wait_for_timeout(150)
                    args = [sel, prose, tabs_sel, badge_sel, glossary]
                    res = bool(r.get("results"))
                    rows = [{"state": "open", "results": res, **await page.evaluate(MEASURE, args), "focus_lost": await focus_lost(page, sel)}]
                    if with_tabs:
                        tabs = page.locator(f"{sel} {tabs_sel}")
                        for i in range(min(await tabs.count(), 20)):
                            t = tabs.nth(i)
                            if not await t.is_visible():
                                continue
                            name = (await t.inner_text()).strip()[:24]
                            await t.click()
                            await page.wait_for_timeout(120)
                            rows.append({"state": f"tab:{name}", "results": res, **await page.evaluate(MEASURE, args), "focus_lost": await focus_lost(page, sel)})
                    out["screens"][f"{loc}|{w}|{r['name']}"] = {"rows": rows, "errors": list(errors), "ext_hosts": sorted(ext)}
                    errors.clear()
                    ext.clear()
                await page.close()
        await browser.close()
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, help="URL prefix routes are appended to")
    ap.add_argument("--routes", nargs="*", default=[""], help='routes; "" is the home')
    ap.add_argument("--routes-file", type=Path, help="JSON list of routes (strings or {name, path, click})")
    ap.add_argument("--locale", action="append", default=None, help="repeatable; default ja-JP, en-US, de-DE")
    ap.add_argument("--width", action="append", type=int, default=None, help="repeatable; default 390 and 1440")
    ap.add_argument("--selector", default="main", help="main content container")
    ap.add_argument("--prose", default="p, li, dd, .hint", help="selector for prose (sentences are counted here)")
    ap.add_argument("--tab-selector", default="[role=tab]")
    ap.add_argument("--badge-selector", default="", help="selector of source / confidence notes on results (K13)")
    ap.add_argument("--glossary", type=Path, help="JSON list of abbreviations that are explained (not counted in K8)")
    ap.add_argument("--tabs", action="store_true", help="also click every tab and measure")
    ap.add_argument("--exe", help="path to a Chromium executable (optional)")
    ap.add_argument("-o", "--out", type=Path, default=Path("scan.json"))
    a = ap.parse_args()
    routes = json.loads(a.routes_file.read_text(encoding="utf-8")) if a.routes_file else a.routes
    glossary = json.loads(a.glossary.read_text(encoding="utf-8")) if a.glossary else []
    res = asyncio.run(scan(a.base, routes, a.locale or ["ja-JP", "en-US", "de-DE"], a.width or [390, 1440],
                           a.selector, a.prose, a.tab_selector, a.badge_selector, glossary, a.tabs, a.exe))
    a.out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(res['screens'])} screens -> {a.out}")


if __name__ == "__main__":
    main()
