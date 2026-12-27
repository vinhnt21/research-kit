# Page structure

Order the page so that nothing depends on something explained later. Give each part one `<section>`; the six marked parts carry `data-part`, which `check-page.py` requires.

| Part | `data-part` | What the reader gets |
| --- | --- | --- |
| Opening | | One `<h1>` that states the main finding in plain words. One or two paragraphs with a concrete situation from the paper. A box listing what the reader can do after reading |
| The paper in one minute | `summary` | Problem, objective, and two to four findings with their numbers. The overview figure, whose blocks link to the sections |
| Problem | `problem` | Input, output, and the decision the paper supports. Definitions of the terms used everywhere. A real example from the data when it may be shown |
| Data | | What one record is, how it was collected, how it was split, and the property that makes the problem hard |
| Prerequisites | | Only the mathematics or domain facts the method uses, each with a small numeric example |
| Method | `method` | One figure of the whole method, then one subsection per component |
| Experiment design | | Comparisons, metrics, protocol, and the guard against leakage or bias |
| Results | `results` | One subsection per main table or figure, each with a finding, its size, and its uncertainty |
| Use | | What the result changes in practice, only as far as the paper supports |
| Limits | `limits` | What the paper does not claim, assumptions, and untested conditions |
| Summary table | | Each objective with its answer, evidence, and location in the paper |
| Exercises | | Three to six tasks with solutions in `<details>`; at least one is a calculation and one is an interpretation |
| Glossary and sources | `sources` | Terms with short definitions, notation, the paper's citation and version, and what in the page is background or invented |

Merge or drop an unmarked part when the paper has nothing for it. A theory paper replaces data and experiment design with assumptions and proof ideas. A survey replaces the method with its selection procedure and taxonomy.

## Explaining a formula

Give each formula that the reader needs the same four steps:

1. **Idea**: the purpose in one to three sentences without symbols.
2. **Formula**: a box with a name, the formula, and every symbol defined directly below, with its unit or range.
3. **Worked example**: small numbers carried to the result by hand. Mark the wrapper `data-kind="worked-example"`. Say whether the numbers come from the paper or are invented.
4. **Behavior**: what happens at the extremes, in words or in a lab.

Skip a formula the reader does not need, and say where the paper gives it.

## Explaining a result

Write the finding, then the number with its uncertainty and sample size, then the comparison, then the meaning. Explain how to read an interval or a test the first time one appears. Give negative and indeterminate results the same space as positive ones. Put the limit of a result next to it in a `box caution`.

## Figures

Plan at least three for a detailed page: an overview, a mechanism, and a result. Add one wherever the reader must hold more than three related items at once. Do not add a figure that repeats a sentence. Use the same icon and color for the same concept everywhere on the page.

A figure of the paper's own may be embedded when the user has the right to reuse it; name its number in the caption. Otherwise redraw the idea from the source.

## Interactive labs

Add a lab only where changing a value teaches something a static figure cannot, usually one to three per page.

- Use the exact formula from the section, and check the default setting against the worked example.
- Label every control, show its value, and describe the outcome in a sentence with `aria-live="polite"`.
- Say what the lab holds fixed. Do not present its output as a result of the paper.
- Keep the page complete for a reader who prints it or never touches a control.

## Components

| Need | Markup |
| --- | --- |
| Definition or formula | `<div class="box"><p><strong>Definition 1 (Name).</strong> …</p></div>` |
| Limit or common misreading | `<div class="box caution">…</div>` |
| Figure | `<figure data-figure="name"><strong>Claim.</strong> How to read it.</figure>` with `figures/name.svg`; an image also needs `data-alt` |
| Wide table | `<div class="table"><table>…</table></div>`, with `class="num"` on numbers |
| Lab | `<div class="lab">` with a `<label for>` for each control |
| Exercise solution | `<details><summary>Solution</summary>…</details>` |

Write a literal dollar sign as `\$`. Set `id` on each `h2` that a figure links to; the builder creates the others and the contents list from `h2` and `h3`. Keep those headings short enough to scan, about ten words at most.
