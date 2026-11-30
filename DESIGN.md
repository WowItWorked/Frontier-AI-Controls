# DESIGN.md — Frontier AI Controls

The design system for this dashboard. **Use only these tokens.** If a sibling
project on emergingtechrisk.com adopts this file, reuse these tokens rather than
inventing new ones.

## Color tokens

Cool, slightly tinted slate neutrals carry structure on the detail views. One primary
accent (teal) and one secondary accent (slate blue). Muted status colors are reserved
for value tiers. The executive brief adds a deep-teal hero band.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | `#F4F6F8` | `#0D1015` | Page ground. Dark is near-black, never `#000`. |
| `--surface` | `#FBFCFD` | `#151920` | Cards, panels, header. One step off `--bg`. |
| `--sunken` | `#EBEEF2` | `#1C212A` | Wells, inline code, score-bar tracks. |
| `--ink` | `#141A22` | `#E4E8EE` | Primary text, headings, score-bar fill. |
| `--muted` | `#566170` | `#98A2B0` | Secondary text, metadata, form-control borders. |
| `--line` | `#DADFE6` | `#28303B` | Dividers and card borders (decorative only). |
| `--accent` | `#0B6B63` | `#4FC1B2` | Deep teal. Links, focus rings, current nav item, pressed filters; on the brief, priority numbers, card rules, and the "defender" side of the chart. |
| `--accent-soft` | `#E2F0EE` | `#11302C` | Background of the current nav item and pressed filters. |
| `--accent-2` | `#3F5CA8` | `#A5B6EE` | Secondary accent, slate blue. Brief only: impact rules, leadership-decision cards, the "attacker" side of the chart. |
| `--accent-2-soft` | `#E6EBF7` | `#1B2238` | Band behind the leadership-decision section. |
| `--signal` | `#9C4A1E` | `#EE9A6C` | Burnt sienna. **Only** items needing a human decision (see rule below). |
| `--status-critical` | `#8C3B3B` | `#E09A9A` | "Critical" value tier label. |
| `--status-warn` | `#7F5E12` | `#D6B465` | Reserved. |
| `--status-ok` | `#2E6646` | `#83C59F` | Reserved. |
| `--hero-bg` | `#0B4F48` | `#0F2D2A` | Brief hero band. |
| `--hero-panel` | `#093F3A` | `#0A201E` | Chart panel inside the hero. |
| `--hero-track` | `#0F5F57` | `#163C38` | Empty bar track in the chart (decorative well). |
| `--hero-line` | `#2F6E67` | `#2A4D49` | Hero borders. |
| `--hero-ink` | `#F2F8F7` | `#E9F2F1` | Hero text, solid hero button, "door left open" outline. |
| `--hero-muted` | `#BCD9D4` | `#A9C7C2` | Hero labels and axis. |
| `--hero-attack` | `#B9C8F7` | `#A9BAF0` | Chart bar: when criminals can use a weakness. |
| `--hero-defend` | `#7FE6D5` | `#6FD8C7` | Chart bar: when the fix is in place. |

**Why:** slate neutrals read as modern and calm, with no stock look. Deep teal avoids
default blue and purple gradients, and slate blue gives the brief a second, cooler
note without introducing a rainbow. Color on the brief is wayfinding (teal for what
you do, blue for what happens to you), never status. Burnt sienna is warm enough
that the signal can never be mistaken for the accent.

### Signal rule

`--signal` marks **only** items that need a human decision: an escalation, a
regulator action, or a deadline within two business days. It is never decorative,
and it is never used for risk tiers. The current dashboard has **no** such items,
so the signal color is defined but unused. That is the correct outcome, not an
omission.

### Contrast (WCAG 2.1 AA, verified)

Every text token (`ink`, `muted`, `accent`, `signal`, `status-*`) meets at least
4.5:1 on every surface (`bg`, `surface`, `sunken`, `accent-soft`) in both themes.
The lowest pair is light `--status-warn` on `--accent-soft` at 5.11:1. Re-run
`tools/contrast.py` after any token change. The hero tokens pass as well: hero text is
at least 6.3:1 on `--hero-bg` and 7.9:1 on `--hero-panel`, and the chart bars are
at least 4.5:1 against their track. The track itself is a decorative well.

## Type

| Role | Face | Notes |
|---|---|---|
| Display | **Manrope** (variable) | Headings and control names. Weights 600–800. |
| Body | **Inter** (variable) | 16px minimum (17px from 768px). Line-height 1.6. |
| Mono | **JetBrains Mono** (variable) | Labels, metadata, ranks, evidence tags. |

All three are self-hosted from `fonts/` (latin subset, woff2, SIL OFL 1.1; the
licenses sit alongside the font files). No font CDN.

Hierarchy comes from size and weight, not color. The scale is 14 (mono labels),
16 (body), 18, 22, 28 and 36–44 (page title).

## Behavior

- **Theme:** follows `prefers-color-scheme`. The header toggle stores an explicit
  override (`localStorage`, wrapped in try/catch). `?theme=dark|light` forces a
  theme for testing.
- **Expand/collapse:** native `<details>`/`<summary>` for controls, vendors and
  audiences.
- **No-JS:** a `<noscript>` summary (ranked controls, extended list, vendors by
  domain) is generated from the data by `tools/build-noscript.mjs`. Re-run it after
  editing data.
- **Print:** renders every view, expands all `<details>`, and hides navigation,
  search, the theme toggle and filters.
- **Permalinks:** every control (`#/controls/c9`) and vendor (`#/vendor/xbow`) has
  a stable link. Legacy `#/controls/7` links resolve to the July 2026 control.
- **Restraint:** no gradients, glass effects or hover animation. Hover only changes
  the underline or border.
- **Motion (brief only):** the hero chart ("How long does a new weakness stay open?")
  animates three scenarios, Before, Now and With the five priorities, advancing every
  6s. It has a Pause/Play control (WCAG 2.2.2), and choosing a scenario stops
  auto-play. With `prefers-reduced-motion`, it shows a static "Now" scene and
  doesn't auto-play. Print shows "Now" fully drawn.
- **Front page:** the executive brief is the landing page. It has no side
  navigation; a Menu button opens the sections, and "Go deeper" cards link to every
  view.
- **Voice:** second person ("you", "your organization"). Never "our" or "we",
  except inside quotations.

## Evidence labels

| Label | Meaning |
|---|---|
| **Confirmed** | Checked against a primary source: a regulator document, a company press release, or an incident report. Listed under Sources. |
| **Vendor-reported** | The company's own claim: customers, ARR, capability descriptions. |
| **Assessment** | The author's judgment: rankings, tiers, fit, strengths and considerations, comparison scores. |

## Neutrality

No institution names or logos for the author's employer. Vendors and regulators
appear only as subject matter, as text. The visible banner states that this is a
personal, AI-assisted prototype.

## Acceptance checks (run before every release)

`tools/acceptance.py` covers horizontal overflow at 320, 375, 414, 768, 1024,
1100, 1280 and 1440 px; tap targets of at least 44px; body text of at least 16px
on mobile; axe contrast in both themes; and screenshots. Run Lighthouse
accessibility (≥ 95) separately in both themes.
