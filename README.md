# Frontier AI Risk Reduction

An interactive, single-file dashboard summarizing the security controls that most
reduce **frontier-AI risk** for a large regulated bank — the controls ranked by
risk-reduction value, the leading vendors mapped to each, a relative vendor
comparison, third-party expectations, and the desired end state.

It is a self-contained briefing tool: one `index.html` plus self-hosted fonts in `fonts/`.
No build step and no runtime dependencies. Design tokens and rules live in `DESIGN.md`.
With JavaScript off, a generated text summary (`<noscript>`) shows the ranked controls,
the extended list, and vendors by domain.

## Views

- **Overview & Methodology** — how frontier AI changes the risk, what the dashboard covers, and how the rankings/tiers/vendor lists were built.
- **Control Rankings** — the ten controls ranked by risk-reduction value, each with why it ranks there, the required shift, what to measure, and supporting vendors.
- **Leading Vendors** — representative market leaders across all control domains, with strengths, considerations, and references.
- **Vendor Comparison** — a relative 1–5 read of same-category peers on capability, autonomy, maturity, and enterprise scale.
- **Third-Party Expectations** — what to expect from vendors, scaled by tier, with survey questions, good answers, and red flags.
- **End State** — five statements that define "done," and the evidence each audience (board, regulators, exec committee, clients) sees.

## Running it

Just open `index.html` in any modern browser — double-click it, or serve the folder:

```bash
python -m http.server 8765
# then visit http://localhost:8765/index.html
```

The dashboard is responsive: a desktop sidebar layout, and on mobile a top app bar
with a hamburger menu and search.

### Deep links

Each view is addressable via the URL hash — e.g. `index.html#/controls/c9`,
`index.html#/tools/Identity`, `index.html#/compare` — so a specific control or
vendor is a shareable link. Control links use stable ids (`c1`–`c10`), so they survive re-ranking;
legacy numeric links (`#/controls/7`) resolve to the control they pointed at under the July 2026 ranking.

## Editing the content

All content lives in a clearly marked `===== DATA =====` section near the top of the
`<script>` block in `index.html`. Controls, vendors, comparison scores, third-party
expectations, and the end-state pillars are plain JavaScript objects/arrays — edit
them and reload, then run `node tools/build-noscript.mjs` to refresh the no-JS summary.
Styling uses only the tokens recorded in `DESIGN.md`.

## Acceptance checks

`python tools/acceptance.py http://localhost:8765/index.html path/to/axe.min.js ./shots`
checks horizontal overflow at 8 widths, 44px tap targets, 16px body text, axe WCAG AA
in both themes, signal-color usage, and the no-JS summary. Run Lighthouse accessibility
separately (`?theme=dark` forces dark mode).

## Sources & disclaimer

Built entirely from publicly available information — vendor websites, public
benchmarks, press coverage, and analyst commentary (see each vendor card's
references). It contains no non-public data. Rankings and vendor lists reflect a
point-in-time view (November 2026; first published July 2026) of a fast-moving market and are a decision aid, not a
control assessment or a procurement recommendation.
