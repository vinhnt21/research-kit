---
name: rk-explain
description: "Explain one research paper as a detailed, self-contained HTML page: problem, prerequisites, method, formulas with worked examples, results, limits, and exercises, with icon-led figures from rk-academic-visualize and a floating contents button. Use for a paper explainer or reading companion. Not for the manuscript (rk-write), a talk (rk-report), or a literature survey (rk-survey)."
license: Apache-2.0
compatibility: "python3 to build and check the page; pandoc when it has formulas. Works best with rk-academic-visualize installed."
metadata:
  author: vinhnt
  version: "1.0.0"
  stage: "06-outputs"
---

# Explain a paper on one page

Turn one paper into a single HTML page that a reader outside its subfield can follow from the problem to the limits, check by hand, and open offline. The page teaches what the paper says. It adds no result, and it labels every example the paper does not contain.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

The page uses the language of its readers: the language the user asks for, otherwise the language the user writes in. Give the English term once beside its translation when the paper uses it.

## Rules that always hold

- **Every statement about the paper has a source.** Record each number, formula, and claim with its page, table, equation, or output file in [the explanation record](assets/explain-record.md) before writing the page. Leave out what cannot be traced.
- **Three kinds of content stay apart**: what the paper reports, background knowledge, and examples made for teaching. Label invented numbers as invented where they appear.
- **State, do not ask.** Headings and prose make statements. Follow [references/explanation-style.md](references/explanation-style.md).
- **Figures come from `rk-academic-visualize`**, in its `blog` profile: an icon in every block, few words, complete meaning, no icon credit shown.
- **One file, no network.** Styles, scripts, figures, and formulas are inside the HTML.
- **The contents list opens from a fixed button in the corner.** The template provides it; do not add a sidebar.
- **An unpublished paper stays private.** Keep the page local. Publishing or sending it is a human decision.

## Procedure

1. **Read the whole paper**, including tables, appendices, and captions. When the authors' code or outputs are available, use them to confirm definitions and numbers. Fix the reader level and the page language. If the user gave neither, assume a graduate student from a neighboring field and say so.
2. **Fill the record.** List the claims, numbers, formulas, terms, and limits with their sources. Note every conflict between text and table; report it instead of choosing silently.
3. **Plan the page** with [references/page-structure.md](references/page-structure.md): sections, the one message of each, and which need a figure, a worked example, or an interactive lab.
4. **Make the figures.** Read `rk-academic-visualize` and give it one brief per figure: message, parts, links, source, output `blog`. Save `figures/<name>.svg` and run its `check-svg-layout.py --profile blog`, adding `--chart` for data charts. If that skill is not installed, say so, then draw simple inline SVG under the same rules: one icon per block, labels of 1 to 4 words, text of at least 12 px at 760 px wide.
5. **Write the content fragment** `content.html` using the components in [the example fragment](assets/example/content.html). Write formulas as `$...$` or `$$...$$` and place figures with `data-figure`. Put lab code in `labs.js`; see [the example script](assets/example/labs.js).
6. **Build and check** from this skill's directory:

   ```bash
   python3 scripts/build-page.py <dir>/content.html --lang vi --script <dir>/labs.js --out <dir>/<page>.html
   python3 scripts/check-page.py <dir>/<page>.html
   ```

   Fix every error and judge each warning. When `rk-write` is installed, also run its `check-prose.py` on the fragment.
7. **Look at the page** in a browser at desktop and phone width, in both themes. Open and close the contents button, follow a link, move every control to both ends, and compare each displayed number with the record. If no browser is available, say that the visual check did not run.

Keep the fragment, figures, script, and record beside the built page so it can be rebuilt. The default folder is `06-outputs/explainer/`.

## Return

Return the path of the HTML file and its sources, the assumed reader level, the results of the checks, and any claim, number, or formula that could not be traced or that conflicts inside the paper.
