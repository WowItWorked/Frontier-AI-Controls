"""Acceptance checks for the Frontier AI Controls dashboard (see DESIGN.md).

Usage:  python tools/acceptance.py BASE_URL AXE_JS_PATH SHOT_DIR
Needs:  pip install playwright; a Chrome/Chromium binary (CHROME env var).
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE, AXE, SHOTS = sys.argv[1], sys.argv[2], sys.argv[3]
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
WIDTHS = [320, 375, 414, 768, 1024, 1100, 1280, 1440]
VIEWS = ["brief", "overview", "controls", "tools", "compare", "endstate", "progress"]
THEMES = ["light", "dark"]
SIGNAL = {"light": "rgb(156, 74, 30)", "dark": "rgb(238, 154, 108)"}
fails = []

OPEN_ALL = "document.querySelectorAll('details').forEach(d => d.open = true)"
OVERFLOW = "document.documentElement.scrollWidth - window.innerWidth"
TAP = """() => {
  const bad = [];
  document.querySelectorAll('a, button, summary, input, [role=button]').forEach(el => {
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;                       // not rendered
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden') return;
    // WCAG 2.5.8 inline exception: links inside running text (p, dd, li text, footer)
    if (el.tagName === 'A' && el.closest('p, dd, footer, .prose li, .aud li') && !el.closest('.chips') && cs.display === 'inline') return;
    if (el.classList.contains('skip')) return;              // off-screen until focused
    if (r.height < 44 || r.width < 44) bad.push(`${el.tagName.toLowerCase()}.${el.className}: ${Math.round(r.width)}x${Math.round(r.height)} "${(el.textContent||'').trim().slice(0,40)}"`);
  });
  return bad;
}"""
FONTS = """() => {
  const bad = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || el.closest('[hidden], .sr-only, svg')) continue;
    if (/Mono/.test(cs.fontFamily)) continue;                // mono = labels/metadata
    const r = el.getBoundingClientRect(); if (!r.width) continue;
    if (parseFloat(cs.fontSize) < 16) bad.add(`${el.tagName.toLowerCase()}.${el.className} ${cs.fontSize} "${n.textContent.trim().slice(0,30)}"`);
  }
  return [...bad];
}"""
SIGNAL_SCAN = """(sig) => {
  const hits = [];
  document.querySelectorAll('*').forEach(el => {
    const cs = getComputedStyle(el);
    for (const p of ['color','backgroundColor','borderTopColor','borderLeftColor','outlineColor','fill','stroke'])
      if (cs[p] === sig) { hits.push(`${el.tagName.toLowerCase()}.${el.className} (${p})`); break; }
  });
  return hits;
}"""

async def main():
    report = {"overflow": [], "tap": [], "fonts": [], "axe": {}, "signal": {}, "nojs": [], "console": []}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        axe_src = open(AXE).read()
        for theme in THEMES:
            for w in WIDTHS:
                mobile = w < 768
                ctx = await br.new_context(viewport={"width": w, "height": 900}, is_mobile=mobile, has_touch=mobile)
                pg = await ctx.new_page()
                pg.on("pageerror", lambda e: report["console"].append(str(e)))
                for v in VIEWS:
                    await pg.goto(f"{BASE}?theme={theme}#/{v}"); await pg.wait_for_timeout(150)
                    await pg.evaluate(OPEN_ALL); await pg.wait_for_timeout(50)
                    ov = await pg.evaluate(OVERFLOW)
                    if ov > 0: report["overflow"].append(f"{theme} {w}px {v}: +{ov}px")
                    if w == 375:
                        report["tap"] += [f"{theme} {v}: {x}" for x in await pg.evaluate(TAP)]
                        report["fonts"] += [f"{theme} {v}: {x}" for x in await pg.evaluate(FONTS)]
                        await pg.add_script_tag(content=axe_src)
                        res = await pg.evaluate("async () => { const r = await axe.run(document, {runOnly: {type:'tag', values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}}); return r.violations.map(v => v.id + ' (' + v.nodes.length + '): ' + v.nodes.slice(0,3).map(n => n.target.join(' ')).join(' | ')); }")
                        if res: report["axe"][f"{theme} {v}"] = res
                        hits = await pg.evaluate(SIGNAL_SCAN, SIGNAL[theme])
                        report["signal"][f"{theme} {v}"] = hits
                await ctx.close()
            # screenshots 375 + 1280
            for w in (375, 1280):
                ctx = await br.new_context(viewport={"width": w, "height": 900}, is_mobile=w < 768, device_scale_factor=2 if w < 768 else 1)
                pg = await ctx.new_page()
                for v in ("brief", "controls/c9"):
                    await pg.goto(f"{BASE}?theme={theme}#/{v}"); await pg.wait_for_timeout(300)
                    if v != "brief": await pg.evaluate("window.scrollTo(0,0)")
                    await pg.screenshot(path=f"{SHOTS}/{theme}-{w}-{v.split('/')[0]}.png", full_page=False)
                await ctx.close()
        # JS disabled
        for w in (320, 375, 1280):
            ctx = await br.new_context(viewport={"width": w, "height": 900}, java_script_enabled=False)
            pg = await ctx.new_page()
            await pg.goto(BASE); await pg.wait_for_timeout(200)
            txt = await pg.inner_text("body")
            sw = await pg.evaluate("document.documentElement.scrollWidth")
            ok = "five priorities" in txt and "the ten controls, ranked" in txt and "Agent containment" in txt and "AI-assisted prototype" in txt
            report["nojs"].append(f"{w}px: summary visible={ok} overflow={sw > w}")
            await pg.screenshot(path=f"{SHOTS}/nojs-{w}.png")
            await ctx.close()
        await br.close()
    print(json.dumps(report, indent=1))
    bad = report["overflow"] or report["tap"] or report["fonts"] or report["axe"] or report["console"] or any(("visible=False" in x) or ("overflow=True" in x) for x in report["nojs"])
    sys.exit(1 if bad else 0)

asyncio.run(main())
