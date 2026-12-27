---
name: rk-write
description: "Draft or revise a research paper in direct declarative prose, including section roles, claim-evidence alignment, and reviewer responses. Progress reports and talks belong to rk-report. Not for literature search or running analyses."
license: Apache-2.0
compatibility: "Optional python3 for the prose check."
metadata:
  author: vinhnt
  version: "3.0.0"
  stage: "05-manuscript"
---

# Draft or revise the paper

Draft or revise publication prose so each section, paragraph, and reviewer reply stays tied to evidence already in hand. A progress report or a talk belongs to `rk-report`. A literature search and an analysis run are outside this skill.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Writing style

Write every piece in one style: state the point in a plain declarative sentence, then give its evidence. Follow [references/writing-style.md](references/writing-style.md) before writing a paragraph. These rules always hold, unless the venue or the authors decide otherwise:

- **State, do not ask.** No direct or rhetorical question in prose, headings, or captions. Write a research question as an objective or a tested hypothesis. Quote a survey item or a reviewer as quoted material.
- **Point first, one idea per sentence**, usually 15 to 25 words, with the actor as subject and the action as verb.
- **One name per concept, numbers in place of adjectives**, and one hedge on the claim that needs it.
- Cut filler, announcements of what comes next, and repeated sentences. Keep every condition and limit the claim depends on.

## Evidence rules

One substantive claim needs one source. Abstract and conclusion may not outrun results. One message per paragraph, stated first, then a reverse outline. Separate fatal flaw, fixable gap, missing evidence, and style preference. Do not promise an unrun experiment. Authorship and submission stay with human authors. Do not send confidential review text to an external service.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

Publication prose stays in the manuscript's language. Talk about that draft in the working language. If the manuscript has no language yet, ask before writing paragraphs.

## Procedure

Read the paper's scientific notes before editing its files or stating a result. When a venue is in scope, read that venue's current instructions as well. Those instructions win over this skill's section guide. IMRaD is optional.

Open one reference for the branch you are in.

1. Listing or checking claims: follow [references/claim-evidence.md](references/claim-evidence.md) and the blank rows in [assets/claim-evidence-record.md](assets/claim-evidence-record.md). Leave the source empty when it has not been opened.
2. Drafting or revising one section: follow [references/section-roles.md](references/section-roles.md) for that section's job. Skip the other section jobs until their text is the task.
3. Testing whether paragraphs carry: follow [references/paragraph-flow.md](references/paragraph-flow.md) after the prose exists.
4. Checking the style of finished prose: run `python3 scripts/check-prose.py <draft>` from this skill's directory. Rewrite every direct question it reports and judge each warning. If Python is unavailable, apply the eight rules by hand and say the check did not run.
5. Reviewing a manuscript or answering a reviewer: follow [references/review-and-response.md](references/review-and-response.md). When auditing a full section or running a mock peer review, prefer a fresh-context read-only subagent (if supported) to avoid drafting bias.

A figure or table is optional. Include one only when it shows a verified result more clearly than a sentence, and keep its values aligned with the prose.

## Return

Return the requested draft or revision after the style check passes. With it, list every substantive claim whose source is still empty. Name the authorship, disclosure, ethics, and submission decisions that remain with the human authors.
