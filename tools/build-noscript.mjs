// Regenerates the <noscript> summary in index.html from the DATA section.
// Run after editing data:  node tools/build-noscript.mjs
import fs from "node:fs";
import vm from "node:vm";

const file = new URL("../index.html", import.meta.url);
const html = fs.readFileSync(file, "utf8");
const a = html.indexOf('"use strict";');
const b = html.indexOf("/* ===== APP-START ===== */");
if (a < 0 || b < 0) throw new Error("DATA markers not found");
const ctx = {};
vm.createContext(ctx);
vm.runInContext(html.slice(a, b) + ";this.D={CONTROLS,EXTENDED,TOOLS,DOMAINS,MEDLOW_NOTE,BRIEF};", ctx);
const { CONTROLS, EXTENDED, TOOLS, DOMAINS, MEDLOW_NOTE, BRIEF } = ctx.D;

const out = `
<div class="nojs">
  <p class="disclaimer" style="border:1px solid var(--line); border-radius:var(--radius)"><strong>Personal project · AI-assisted prototype.</strong> Public sources only; not affiliated with any institution; not vetted for decisions.</p>
  <p class="label" style="margin-top:24px">${BRIEF.label}</p>
  <h1>${BRIEF.headline}</h1>
  <p class="lede">${BRIEF.lede}</p>
  <h2>Where to start: five priorities</h2>
  <ol>${BRIEF.priorities.map(p => `<li><strong>${p.t}.</strong> ${p.b}</li>`).join("")}</ol>
  <h2>What “done” looks like</h2>
  <ul>${BRIEF.done.map(d => `<li>${d}</li>`).join("")}</ul>
  <h2>What we need from leadership</h2>
  <ul>${BRIEF.decisions.map(d => `<li><strong>${d.t}.</strong> ${d.b}</li>`).join("")}</ul>
  <p class="note">This is a text summary of the Frontier AI Controls dashboard. Turn on JavaScript for vendor profiles, comparisons, third-party expectations, and sources. Data as of November 2026; rankings are the author’s assessment.</p>
  <h2>For specialists: the ten controls, ranked</h2>
  <ol>${CONTROLS.map(c => `
    <li><strong>${c.name}</strong> — ${c.value}. <span class="muted">${c.tag}.</span><br>${c.why}</li>`).join("")}
  </ol>
  <h2>Beyond the top ten</h2>
  <ul>${EXTENDED.map(e => `<li><strong>${e.n}. ${e.name}</strong> — ${e.why}</li>`).join("")}</ul>
  <p class="note">${MEDLOW_NOTE}</p>
  <h2>Leading vendors by domain</h2>
  <ul>${DOMAINS.filter(d => d.key !== "All").map(d => `<li><strong>${d.label}:</strong> ${TOOLS.filter(t => t.domain === d.key).map(t => t.name).join(", ")}</li>`).join("")}</ul>
  <p class="note">Vendor lists are illustrative, not an approved shortlist. Capabilities are as reported by vendors and public sources.</p>
</div>
`;
const start = "<!-- NOSCRIPT:START -->", end = "<!-- NOSCRIPT:END -->";
const i = html.indexOf(start), j = html.indexOf(end);
if (i < 0 || j < 0) throw new Error("NOSCRIPT markers not found");
fs.writeFileSync(file, html.slice(0, i + start.length) + "\n<noscript>" + out + "</noscript>\n" + html.slice(j));
console.log("noscript summary rebuilt:", CONTROLS.length, "controls,", TOOLS.length, "vendors");
