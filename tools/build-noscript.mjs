// Regenerates the <noscript> summary in index.html from the DATA section.
// Run after editing data:  node tools/build-noscript.mjs
import fs from "node:fs";
import vm from "node:vm";

const file = new URL("../index.html", import.meta.url);
const html = fs.readFileSync(file, "utf8");
const a = html.indexOf('"use strict";');
const b = html.indexOf("/* ========================================================================== *\n *  ===== STATE");
if (a < 0 || b < 0) throw new Error("DATA markers not found");
const ctx = {};
vm.createContext(ctx);
vm.runInContext(html.slice(a, b) + ";this.D={CONTROLS,EXTENDED,TOOLS,DOMAINS,MEDLOW_NOTE,BRIEF};", ctx);
const { CONTROLS, EXTENDED, TOOLS, DOMAINS, MEDLOW_NOTE, BRIEF } = ctx.D;

const out = `
<div style="max-width:860px; margin:0 auto; padding:24px 20px 64px; font-family:system-ui, sans-serif; line-height:1.6; color:#14171A;">
  <p style="background:#FBF1DD; border:1px solid #ECD3A0; border-radius:6px; padding:10px 14px;"><strong>Prototype — for demonstration purposes only.</strong> Content has not been fully vetted and should not be relied upon for decision-making purposes.</p>
  <p style="margin-top:24px; font-size:12px; letter-spacing:0.08em; text-transform:uppercase; color:#6B747C;">${BRIEF.label}</p>
  <h1>${BRIEF.headline}</h1>
  <p style="font-size:18px;">${BRIEF.lede}</p>
  <h2>Where to start: five priorities</h2>
  <ol>${BRIEF.priorities.map(p => `<li><strong>${p.t}.</strong> ${p.b}</li>`).join("")}</ol>
  <h2>What “done” looks like</h2>
  <ul>${BRIEF.done.map(d => `<li>${d}</li>`).join("")}</ul>
  <h2>What leaders need to decide</h2>
  <ul>${BRIEF.decisions.map(d => `<li><strong>${d.t}.</strong> ${d.b}</li>`).join("")}</ul>
  <p style="color:#4D555C;">This is a text summary of the Frontier AI Controls dashboard. Turn on JavaScript for vendor profiles, comparisons, third-party expectations, and sources. Data as of November 2026; rankings are the author’s assessment.</p>
  <h2>For specialists: the ten controls, ranked</h2>
  <ol>${CONTROLS.map(c => `
    <li><strong>${c.name}</strong> — ${c.value}. <span style="color:#4D555C;">${c.tag}.</span><br>${c.why}</li>`).join("")}
  </ol>
  <h2>Beyond the top ten</h2>
  <ul>${EXTENDED.map(e => `<li><strong>${e.n}. ${e.name}</strong> — ${e.why}</li>`).join("")}</ul>
  <p style="color:#4D555C;">${MEDLOW_NOTE}</p>
  <h2>Leading vendors by domain</h2>
  <ul>${DOMAINS.filter(d => d.key !== "All").map(d => `<li><strong>${d.label}:</strong> ${TOOLS.filter(t => t.domain === d.key).map(t => t.name).join(", ")}</li>`).join("")}</ul>
  <p style="color:#4D555C;">Vendor lists are illustrative, not an approved shortlist. Capabilities are as reported by vendors and public sources.</p>
  <p class="noscript-legal"><a href="../terms.html">Terms</a> <a href="../privacy.html">Privacy</a></p>
</div>
`;
const start = "<!-- NOSCRIPT:START -->", end = "<!-- NOSCRIPT:END -->";
const i = html.indexOf(start), j = html.indexOf(end);
if (i < 0 || j < 0) throw new Error("NOSCRIPT markers not found");
fs.writeFileSync(file, html.slice(0, i + start.length) + "\n<noscript>" + out + "</noscript>\n" + html.slice(j));
console.log("noscript summary rebuilt:", CONTROLS.length, "controls,", TOOLS.length, "vendors");
