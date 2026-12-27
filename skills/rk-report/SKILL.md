---
name: rk-report
description: "Write a progress report, result briefing, or research talk from verified outputs of one paper. Manuscript prose belongs to rk-write. Not for inventing results or searching the literature."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.1.0"
  stage: "06-outputs"
---

# Report a verified result

Brief a collaborator only after the headline number can be regenerated from this paper's own outputs. Progress notes, result briefings, and research talks stay here. Manuscript prose, including a results section, belongs to `rk-write`. Visual slide deck production belongs to `rk-academic-visualize`. This skill does not invent a result, search the literature, or submit itself to a venue.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

Order: regenerate the headline number, label exploratory versus confirmatory, then record local paths for code, data, environment, and protocol. Confirmatory means the result matches a freeze made before the outcome was seen. Sharing is a human action.

Lead with question, evidence scope, decision, and uncertainty. One claim per talk segment. Label simulation versus experiment.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

A briefing uses the working language. Numbers, units, and paths stay as they were recorded.

## Procedure

1. Resolve the active paper and read its scientific notes before stating a result.
2. Follow [the report gate](references/report-gate.md). Stop on any headline number the gate cannot regenerate. Keep the exploratory label when a freeze does not exist.
3. Fill [the report record](assets/report-record.md) where this paper already stores notes or talks (or `06-outputs/` in a new workspace). The archive list is local paths for code, data, environment, and protocol. Leave a missing path blank.
4. Write the briefing from that record. Sharing it is a human action outside this skill.

## Briefing

Open with four items, in this order:

1. Objective the work addressed, written as a statement.
2. Evidence scope: what was measured, on which material, and what was left out.
3. Decision the evidence supports.
4. Uncertainty, including a negative or indeterminate outcome that changes the decision.

Write in direct declarative sentences: result first, then its evidence and limit. Do not open a segment or heading with a rhetorical question.

State only numbers the gate regenerated. If the outputs include an interval or other spread, report it with the point value. Do not replace a missing spread with a rounded impression.

For a talk, put one claim in each segment. Label that segment simulation or experiment. Keep units and uncertainty readable. Hand off slide deck construction to `rk-academic-visualize` when a rendered deck is needed.

For a progress note, name the next verifiable step and what would count as done. A pilot stays a pilot.

## Return

Return the briefing or talk outline, the filled record, and any number that could not be regenerated. Name any venue, authorship, or sharing choice a person must make. Do not send the report onward.
