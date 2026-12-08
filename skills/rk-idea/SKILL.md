---
name: rk-idea
description: "Critique an idea into a question, rivals, a discriminating check, and pursue/reframe/defer/reject. Not for literature search, a locked protocol, data analysis, or manuscript drafting. Those belong to rk-survey, rk-method, rk-data, and rk-write."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "02-design"
---

# Critique an idea

Turn a proposal into a question, rivals, one discriminating check, and a labeled judgment: pursue, reframe, defer, or reject. The judgment is a recommendation. It is not a validated result.

Literature search belongs to `rk-survey`. Locking a protocol belongs to `rk-method`. Data analysis belongs to `rk-data`. Manuscript drafting belongs to `rk-write`.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Procedure

Work in order. Open only the reference for the step you are on.

### 1. Separate the problem from the proposal

State the problem or theoretical gap apart from the suggested fix. Name the system, the outcome, the operating regime, the comparison, and the decision the answer would change. Set one claim type: descriptive, associational, predictive, causal, mechanistic, or formal.

If the outcome of interest has already been inspected, mark the idea exploratory. Measuring whether the work can run — size, memory, time, iteration count, or convergence — is allowed. Record that measurement as a feasibility fact beside the question. It does not answer the scientific question.

### 2. State each candidate

Write every idea worth keeping as a candidate proposition with conditions, direction, and timeframe. Keep the mechanism in its own field. Map each construct to a measurement. Use a causal verb only after the estimand fields are filled.

Judge testability and claim language with [hypothesis quality](references/hypothesis-quality.md).

### 3. Record rivals and one discriminating check

List credible accounts that could produce the same appearance. Do not pad the list to a fixed count. For each candidate that might be pursued, record an observable consequence, the assumptions and the regime where they hold, the cheapest comparison, measurement, or proof obligation that separates it from a live rival, and a result that would weaken it.

Specify that check with [rivals and falsification](references/rivals-and-falsification.md).

### 4. Name only the recognition checks that change the judgment

When a bias, an evidence limit, or a fallacy would change pursue, reframe, defer, or reject, apply [biases and fallacies](references/biases-and-fallacies.md). Name the bias, the evidence limit, and the fallacy, in that order, then restate the claim. When none would change the judgment, say so in one line.

### 5. Assign the label

Apply [framing](references/framing.md) after the rivals and any recognition check are written. The label is pursue, reframe, defer, or reject.

### 6. Fill the record

Fill [hypothesis record](assets/hypothesis-record.md) and [rival matrix](assets/rival-matrix.md). Store them where this paper keeps idea notes (or `02-design/` in a new workspace); otherwise return the filled fields in the reply. Leave unknown fields empty. Novelty stays unverified until `rk-survey` has a bounded search for this paper. Do not run that search here. Saving the note does not require a commit.

### 7. Return

Return the question, the claim type, a provisional contribution, the novelty mark, the rival matrix, the discriminating check, the result that would weaken the candidate, and the judgment. If the judgment is defer, name the fact it waits on. Label the whole return as a judgment, not a validated result.
