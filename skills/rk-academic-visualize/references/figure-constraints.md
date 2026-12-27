# Figure contract

These constraints apply to every explanatory figure this skill produces: a paper figure, a slide visual, a blog or explainer-page figure. They are requirements, not suggestions. When a venue rule conflicts, the venue wins; record the exception next to the figure source.

## 1. Brief before drawing

Write these five lines first, in the figure source or the working notes:

1. **Message**: the one sentence the reader should repeat after five seconds.
2. **Output**: `paper`, `paper-wide`, `slide`, or `blog`, with the final width.
3. **Parts**: every block, and the source page, equation, or code that supports it.
4. **Links**: every arrow, its direction, and what moves along it.
5. **Left out**: the detail that goes to the caption or text instead.

A figure with two messages becomes two figures.

## 2. Limits by output

| | `paper` (one column) | `paper-wide` (two columns) | `slide` | `blog` |
| --- | --- | --- | --- | --- |
| Final width | 89 mm (3.5 in) | 183 mm (7.2 in) | 13.33 in | 760 px |
| Smallest label at that width | 7 pt | 7 pt | 14 pt | 12 px |
| Smallest icon at that width | 5 mm (14 pt) | 5.6 mm (16 pt) | 0.45 in | 24 px |
| Words in the whole figure | 40 | 80 | 35 | 80 |
| Blocks in one row | 3 | 5 | 5 | 5 |
| Blocks in the figure | 6 | 10 | 6, then a sequence | 10 |

Journal widths and minimum type differ. The 89 and 183 mm widths follow [Nature's artwork guide](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications), which allows 5 to 7 pt type; this contract keeps 7 pt so the figure survives office printing. Check the target venue and pass its width with `--final-width`.

Word budgets count words with letters, not numbers. Vietnamese gets 1.5 times the budget because one word is written as several syllables.

Design at the final size. Set the `viewBox` so that a 13 to 16 unit label meets the row above, instead of drawing large and shrinking.

## 3. Icons are required

- **Every block that names an object, actor, action, or state carries one icon.** The icon sits above or left of the label, inside the block.
- **The icon must name the block on its own.** Cover the label: a reader in the field should still guess the role. Replace a generic gear, star, or spark that could sit on any block.
- **Same concept, same icon** across every figure of one paper, deck, or page. Different concepts never share an icon.
- **One look per figure**: one language (line or accent), one stroke weight, one size per level, palette color. Follow [visual-assets.md](visual-assets.md) to find and harmonize icons.
- **No icon** on an equation, a code line, a data value, an axis, or a caveat. Mark such a block `class="rkv-plain"`. In a math-heavy flow, put the icon on the panel or stage header and keep the equation blocks plain.
- **Data charts stay charts.** Do not replace bars or points with icons. An icon may identify a category label when it adds recognition.
- **No icon credit in the figure, caption, or slide.** The six pinned libraries are MIT, ISC, or Apache-2.0, which do not ask for a visible credit. The ledger or a comment in the source keeps the license notice. Avoid assets that require a visible credit (CC BY, NIH BioArt) unless no pinned icon can show a specialist object; then their terms apply.

## 4. Few words, complete meaning

- **Label**: 1 to 4 words, a noun for a thing and a verb for an action. An optional second line of at most 5 words gives the one fact that changes the reading ("held-out set", "20 ms frames"). A block never exceeds 10 words.
- **Arrow label**: at most 3 words, and only when direction alone is ambiguous.
- **Never in a figure**: full sentences, questions, bullet lists, a title that repeats the caption, or abbreviations the caption does not expand.
- **Completeness**: compare the figure with the Parts and Links lines. Every part, branch, loop, and exit is drawn or listed in the caption as omitted. Do not reach the word budget by dropping a condition the message depends on.
- **Cover test**: read only the figure, then state the message. If the caption is needed to know what flows where, fix the icon, the label, or the arrow.
- **Caption**: the first sentence states the message as a claim. Then decode colors, dashes, and symbols, and give sample size or source when values appear.

## 5. Layout

- One reading direction, left to right or top to bottom. A return path runs outside the main row, dashed or in the second accent.
- Align blocks to a grid with equal sizes per level. Use the gap tokens in [style-guide.md](style-guide.md) §1.1.
- At most one neutral, one primary, and two semantic accents. Every color meaning also has a shape, dash, or label.
- White or near-white background for paper and blog. Flat fills, no shadows, gradients, 3D, or decorative frames.
- Emphasize one block at most. When everything is highlighted, nothing is.
- Every arrow has a visible stem and touches block edges. No arrow crosses a block, a label, or, where a route exists, another arrow.

## 6. Output formats

| Output | Build | Deliver |
| --- | --- | --- |
| Paper | TikZ or SVG source. Put icons in TikZ with `\includegraphics[width=5mm]{assets/rendered/<icon>.png}`, rendered with `--render-size 600` or converted to PDF. | Vector PDF with embedded fonts, plus source |
| Slide | Native shapes plus icon PNG for PPTX; inline SVG for HTML. Split a flow of more than 6 blocks into a `sequence`. | Editable deck, plus exported PDF |
| Blog or explainer page | Inline SVG with `viewBox`, `role="img"`, and an `aria-label` or `<title>` that states the message. Let a wide figure scroll sideways on phones instead of shrinking its text. | SVG, plus PNG preview |

Start from [the icon-led SVG example](../assets/icon-led-flow.svg) for a simple flow with a return path, or [the two-pass TikZ example](../assets/two-pass-flow.tex) for a math-heavy one.

## 7. Gate

Run the contract check on SVG from this skill's directory, then render and look:

```bash
python3 scripts/check-svg-layout.py figure.svg --profile blog
python3 scripts/check-svg-layout.py figure.svg --profile paper --final-width 85mm
python3 scripts/check-svg-layout.py chart.svg --profile paper --chart
```

Fix every error. Do not mark a block `rkv-plain` only to silence a missing icon. For TikZ, Mermaid, and PPTX, check sections 2 to 5 by eye on the rendered image and say that the automated contract check covers SVG only.

Before delivery, confirm on the rendered image at final size:

- [ ] The message is clear within five seconds.
- [ ] Every named block has a fitting icon, and all icons look like one set.
- [ ] No label can lose a word without losing meaning, and nothing from the brief is missing.
- [ ] No overlap, clipped text, bare arrowhead, or crossed label.
- [ ] The figure still reads in grayscale.
- [ ] Labels, directions, numbers, and formulas match the source.
- [ ] No icon credit, watermark, or placeholder text is visible.
