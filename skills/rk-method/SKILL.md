---
name: rk-method
description: "Choose a design, comparator, precision target, and feasibility or freeze rule before a full run. Not for executing analysis, surveying literature, or drafting the paper."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "02-design"
---

# Choose the method

Settle the design, the comparator, the precision target, and either a pilot stop/go rule or a confirmatory freeze before any full run. Record that choice in a method plan. This skill does not execute the analysis, survey the literature, or draft the paper.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Route

1. [Design choice](references/design-choice.md) — unit, estimand, comparator, randomization, blocking, factorial, and adaptive designs, each with the failure it invites.
2. [Power and precision](references/power-and-precision.md) — effect size, smallest effect of interest, and when a simulation is required.
3. [Feasibility and freeze](references/feasibility-and-freeze.md) — pilot stop/go, and freezing only before the target outcome is seen.

Fill [the method plan](assets/method-plan.md) and store it where this paper keeps design docs (or `02-design/` in a new workspace). It names the estimand, the baseline, what is fixed, and what stays exploratory.

## After the results exist

A plan written after results is exploratory. Do not call it a prior freeze or preregistered, and do not require `prereg.sh`.

## Limits

Do not authorize spending money or submitting external jobs. A completed plan is not permission to collect restricted data or to start the full run.
