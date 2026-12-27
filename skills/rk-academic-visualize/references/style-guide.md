# Slide style, Harvard CS flipbook motion, and visual QA

Build slides from this declarative design grammar rather than cloning a binary `.pptx` template. Keep every slide uncluttered, high-contrast, source-grounded, and visually verified.

## 1. Canvas, typography, and whitespace

- **Aspect ratio:** 16:9 (`13.333 × 7.5 in`, or `960 × 540 pt` / `1920 × 1080 px`).
- **Whitespace:** Keep at least 35–40% open canvas. Maintain generous outer margins (≥ 0.6 in / 48 px) and inner card padding (≥ 0.18 in / 14 px).
- **No slide/page numbers:** Do not place page numbers (`12/40`, `sldNum` placeholders) on slides. Use a subtle section kicker only when orienting a long deck.
- **Typography:** Clean sans-serif (`Inter`, `Helvetica Neue`, `Arial`, or `SF Pro Display`) for prose; monospace (`JetBrains Mono`, `Fira Code`, or `Consolas`) for code.
  - Assertion headline: 24–28 pt bold (1 line preferred, max 2 lines, 6–12 words).
  - Body / diagram labels: 16–20 pt (never shrink below 14 pt to cram content — split into a sequence instead).
  - Micro-source / attribution tag: 10–11 pt muted.
- **Word budget:** Aim for ≤ 35 words per content slide (headline + visible labels). Treat > 40 words as a signal to split into a flipbook sequence or replace prose with a diagram.

### 1.1. Spacing tokens between blocks and arrows

Blocks that do not touch can still crowd the arrow between them until only the arrowhead shows. Size every gap from what sits in it, on a 7.5 in tall slide (scale with canvas height; for SVG, the same ratios of the larger canvas side):

| Gap holds | Minimum | Comfortable |
| --- | --- | --- |
| Nothing (sibling blocks) | 0.09 in (1.2% of height) | 0.2–0.3 in |
| One-headed arrow | 0.30 in (4%) | 0.45 in |
| Two-headed arrow | 0.45 in (6%) | 0.6 in |
| Arrow plus a label beside the stem | label width + 0.3 in | label width + 0.45 in |

Lay blocks out on a grid with these gaps first, then draw connectors edge to edge; never shorten a connector to fit blocks that were placed first. Arrows start and end on the block edge, never inside it. Keep labels above or beside the stem, not on it. When a row cannot fit its blocks with these gaps at ≥ 16 pt labels, drop a block into a flipbook step or a second row instead of compressing the gaps. `check-deck.py` fails gaps and arrows below the minimum; the comfortable column is the design target.

## 2. High-contrast color modes (WCAG AA mandatory)

Every text run MUST satisfy **WCAG 2.1 AA contrast** against its actual container fill (≥ **4.5:1** for body text, ≥ **3.0:1** for large headings ≥ 18 pt and graphical elements). Never place medium-gray or dark text on a saturated/dark fill, or pastel text on a white background.

- **Light Academic (default — best for papers, conferences, print):**
  - Canvas: `#FFFFFF` (or subtle `#F8FAFC` for secondary panels).
  - Primary / Headline: Deep Navy `#123B70` or `#1F4E79` (contrast > 8:1 on white).
  - Body text: Near-black `#111827` (contrast > 17:1 on white).
  - Muted secondary / captions: Slate `#475569` (contrast > 7:1 on white).
  - Structural borders: Light gray `#CBD5E1` (never used for text).
  - Restraint: At most 2 semantic accents (e.g., Crimson `#B91C1C` for bottlenecks/errors, Teal `#0F766E` for verified/success). Always pair color with shape, dash style, or direct text labels for grayscale legibility.
- **Dark CS50 / Code-Heavy (optional — great for CS lectures & live demos):**
  - Canvas: Deep Charcoal `#0F172A` or `#121212`.
  - Primary text: Crisp White `#FFFFFF` (contrast > 15:1).
  - Muted secondary: `#CBD5E1` (contrast > 10:1).
  - Accents: High-contrast syntax hues (Sky `#38BDF8`, Emerald `#4ADE80`, Amber `#FBBF24`, Rose `#FB7185`) — always paired with dark text if used as a solid fill, or used as strokes/text on the dark canvas.

## 3. Harvard CS / CS50 Flipbook-Motion grammar

For pipelines, algorithms, system architectures, memory/data flows, and multi-step proofs, **do not cram everything onto one slide** and **do not use fragile PowerPoint entrance/exit animations**. Instead, build a **flipbook sequence** (3–8 consecutive slides):

1. **One state change per slide:** Each slide adds, highlights, or moves exactly one conceptual piece (a new pipeline stage, a data packet moving from stage A to stage B, a zoomed-in sub-mechanism, or one line of code/derivation).
2. **Anchored geometry (zero jitter):** Persistent nodes stay at the exact same `(x, y)` coordinates across frames unless intentionally shifted (e.g., a Spotlight/Zoom transition where a centered block glides up to become a header while its internals appear below).
3. **Three visual states:**
   - **Active (current step):** Full opacity, primary or accent stroke/fill with high-contrast text.
   - **Completed (prior steps):** Neutral calm fill/border at the exact anchored position so the audience keeps spatial memory.
   - **Upcoming (future steps):** Either omitted until revealed or drawn as a subtle dashed outline.
4. **Smooth motion across both formats:**
   - **PPTX (`python-pptx`):** Name persistent shapes with a matching `!!` prefix across slides in the sequence (e.g., `!!stage_encoder`, `!!data_packet`, `!!arrow_1_2`) and run `scripts/inject-morph.py` to add PowerPoint Morph (`p159:morph option="byObject"`, 0.75s, with `<p:fade/>` fallback). Plays smoothly like Keynote Magic Move in PowerPoint/Keynote and exports cleanly as a static flipbook in PDF.
   - **HTML (Reveal.js / print HTML):** Mark consecutive slides `<section data-auto-animate>` and give persistent elements matching `data-id="..."`. Interpolates smoothly in the browser and prints frame-by-frame to PDF.

## 4. Pictograms and icon grammar

- **Icon-led blocks:** In pipelines, architectures, and comparisons, each block pairs one pictogram with a 2–4 word label. The pictogram sits above or left of the label inside the block's padding. Use [visual-assets.md](visual-assets.md) to pick candidates across libraries.
- **One icon language per deck:** all `line`, or all `accent` (duotone, filled, or line icons on a tinted badge). Equal icon size within a figure (typically 0.45–0.7 in on slides, 24–48 px in a 1920 px figure).
- **Color by role, not by library:** icons take the palette primary; semantic states (bottleneck, verified) use the two accent colors plus a distinct shape or label.
- **Icon rows replace bullets:** three to five short parallel points read better as an icon row (icon + 2–5 word phrase each) than as a bullet list.
- **Required, and never decorative:** see [figure-constraints.md](figure-constraints.md) §3. No icons on equations, caveats, data charts, or titles.

## 5. Composition patterns (choose by content, not a rigid template)

Vary composition naturally across a deck so consecutive slides never feel monotonous:
- **Hero / Section opener:** Full-canvas short title (or one bold claim) with generous whitespace.
- **Visual roadmap (optional alternative to stiff TOC):** A 3–5 step horizontal strip or timeline showing the talk arc.
- **Anchored pipeline / flipbook sequence (`k/N`):** 3–8 consecutive slides stepping through a workflow, architecture, or derivation.
- **Full-width figure / chart:** Spine-free matplotlib/vector chart (no top/right spines, direct bar/line labels, readable axis titles) with one crisp assertion headline.
- **Icon row / pictogram grid:** 3–5 icon + short-phrase pairs replacing a bullet list; or a 2×3 grid of icon cards for components.
- **Split visual + 1–2 callouts:** Diagram or chart on the left (60–65% width) + 1–2 sourced metric callouts or concise takeaways on the right.
- **Worked example / dialogue / code spotlight:** Clean chat pair (`User` / `Agent`), directory tree, or highlighted code block (≤ 12 lines) showing a concrete case.
- **Clean comparison (2 or 3 columns):** Aligned criteria with short phrases, never walls of prose.
- **Equation + annotation:** Editable native OMML (PPTX) or KaTeX/MathJax (HTML) equation with direct variable callouts and one concrete implication.
- **Closing / Q&A:** 1–3 crisp takeaways or a clean Q&A slide (optionally with a short resource/repo/handout line).

## 6. Delivery modes

- **`lecture` (teaching / workshop):** Visual roadmap instead of stiff TOC, heavy use of flipbook sequences (`k/N`), worked examples, concrete tool/code walkthroughs, and actionable closing checklist.
- **`conference_talk` / `research_talk`:** Tight 10–20 min pacing, strict assertion-evidence arc (*problem → gap → method → evidence → limitation → takeaway*), native OMML/LaTeX equations, publication-grade charts, concise on-slide source tags + full citations/caveats in speaker notes.
- **`internal_report`:** Status, verified evidence, risks/decisions, and concrete next steps with owners.

## 7. Strict 3-pillar visual & content QA

Before delivering any deck, run the automated checks (`check-deck.py`, `check-visual-plan.py`) **and** export to PDF/PNG and visually inspect every single slide at readable resolution:

1. **Zero overlaps or collisions:** No shapes sticking together or crowding below the spacing tokens, no arrow reduced to a bare head, no text overflowing boxes, no arrows crossing labels or headers, no clipped edges.
2. **Zero sunken/low-contrast text ("chữ chìm màu nền"):** Every label, badge, axis tick, and equation stands out clearly against its background in both full color and grayscale.
3. **Zero content errors:** Every number, citation, formula, arrow direction, and diagram stage matches the tagged source ledger; no stray slide numbers; no icon credit is shown for the pinned libraries, and a credit required by a specialist asset survives PDF export.
