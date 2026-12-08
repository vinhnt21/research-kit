---
name: rk-data
description: "Inspect, transform, analyze, plot, and verify data or simulation outputs for one paper. Point quantum-model validity to rk-quantum and learned-model leakage to rk-ai. Not for choosing the question (rk-idea), locking a protocol (rk-method), or drafting the manuscript (rk-write)."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "03-data/04-analysis"
---

# Inspect, analyze, and verify

Produce a number, table, or figure that can be reopened. This skill does not choose the research question, lock a protocol, or draft the manuscript.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

Preserve raw inputs (`03-data/raw/` is read-only). Match test and uncertainty to the design unit. Figures need axes, units, denominators, uncertainty, high contrast, and a second encoding besides color. Before a claim, reopen the output. Do not infer causality from association.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Route

Open one reference for the branch in front of you.

- Before changing any value, read [references/inspect.md](references/inspect.md).
- When a comparison, association, or uncertainty statement is about to be computed, read [references/test-choice.md](references/test-choice.md).
- When a figure is about to be drawn, read [references/figures.md](references/figures.md).
- When a result is surprising, impossible, or about to be claimed, read [references/anomalies-and-rerun.md](references/anomalies-and-rerun.md).
- When a number will be stated, fill [assets/analysis-record.md](assets/analysis-record.md).

A quantum-model question — whether a state, operator, circuit, or open-system equation is valid — belongs to `rk-quantum`. A table that is already computed stays here. Splits, leakage, and baselines for a learned model belong to `rk-ai`.

## Procedure

Stay inside the active paper's data permissions. Use its existing environment and run entry points. Do not upload raw data. Prefer sandboxed or worktree-isolated execution when running new transforms or sweeps so raw inputs and tracked results stay protected.

Read the locked design if one exists. Say whether this pass is exploratory or locked. A choice made after seeing the outcome is a deviation, and that part of the pass is exploratory. This skill does not freeze a new protocol.

Preserve raw inputs. Write every transform to a new artifact (for example `03-data/clean/` and `04-analysis/`). Record the code revision or a hash of the analysis files, the library versions that produced the number, the seeds, the configuration, the input identifiers, and the output path.

Start with a case small enough to expose a wrong dimension, a broken join, or an impossible value. Expand to the requested run only inside the approved budget.

For every generated figure, render it to an image and inspect it with the runtime's image-viewing capability before reporting: check for overlapping labels, clipped axes, low-contrast text, grayscale readability, and exact alignment with the reopened numbers.

Before stating a result, ask:

- Did this run follow the declared inputs, seeds, and exclusions?
- Do the estimator, the design unit, and the uncertainty match the design?

Reopen the output file and read the estimate and the uncertainty from it (an isolated read-only subagent may independently re-verify headline numbers when supported). Then fill the analysis record. The claimed number points at those inputs, that code, and that reopened output.

## Deliver

Return the completed analysis record: the pass label, the estimator, the input identifiers, the seeds and configuration, the output path, the number and its uncertainty, negative and indeterminate runs, deviations, and the file that was reopened. Association is not a causal effect. A simulator result describes the declared model.
