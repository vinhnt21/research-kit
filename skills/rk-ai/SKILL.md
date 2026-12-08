---
name: rk-ai
description: "Design or audit an AI or machine-learning experiment (splits, leakage, baselines, metrics, robustness, generative evaluation). Literature is rk-survey, prose is rk-write, circuits are rk-quantum."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "04-analysis"
---

# AI experiment

Use this skill when a claim depends on a learned model, a prediction, or a generated sample. Start from the question, who or what the claim covers, the moment the output is produced, and the decision that output would change. Accuracy is not a causal effect and does not establish a mechanism. This skill does not require a particular framework, model host, or accelerator.

Literature search and citation checks belong to `rk-survey`. Manuscript prose belongs to `rk-write`. Circuits, Hamiltonians, and simulator-versus-hardware evidence belong to `rk-quantum`.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Procedure

1. Read the active paper's scientific notes, data permissions, and evaluation rule before training, scoring, or stating a model result.
2. Name the source, collection period, unit of observation, label construction, inclusion rules, missingness, permissions, and known shifts.
3. When independence, copies, time order, or a fitted transform is in question, follow [Leakage and splits](references/leakage-and-splits.md) and finish it before any score is treated as evidence.
4. When the metric, baseline, budget, ablation, seed, calibration, shift, or generative record is in question, follow [Evaluation](references/evaluation.md).
5. Prefer sandboxed or worktree-isolated runs when testing new training/evaluation scripts so raw data (`03-data/raw/`) and baseline checkpoints stay untouched. Fill [the evaluation record](assets/ml-eval-record.md) and store it where this paper keeps evaluation notes (or `04-analysis/` in a new workspace). The record states the split unit, the baseline, the uncertainty, and whether the result is exploratory or prospectively tested.
6. Read the current official documentation of the library actually used (prefer documentation MCP tools or official docs when available). Stay inside the project's existing environment. Do not upload a restricted dataset or spend external credits unless the task authorizes it.
7. Report the metric with its denominator and uncertainty, the matched baseline, failure modes, any observed shift, and the result status. Predictive accuracy is not a causal effect.

## Stop

Ask which paper applies when more than one paper fits and the task would write, run, or make a paper-specific claim. Stop the audit when the independence unit is unnamed, a transform was fit on rows outside the training fold, or the baseline and the compute budget are not both stated.
