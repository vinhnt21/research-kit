---
name: rk-survey
description: "Use for literature maps, citation checks, and gap statements for one paper. Do not use for idea critique, method choice, data analysis, or manuscript prose. Leave a finished claim to reporting, a quantum run or quantum-network setup to those skills, and model evaluation to the AI skill."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "01-literature"
---

# Survey prior work

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Scope

Use this skill to bound a search, check the sources you will rely on, and write an evidence map or gap statement for the active paper. Idea critique before a search, method choice, data analysis, and manuscript prose are other skills. Stop at the map.

A convenient search is a literature map. Call it a systematic review only when a protocol was followed and the search record shows that protocol, including the inclusion rule and the stop rule.

## Procedure

1. Bound the search before screening. Follow [Search boundary](references/search-boundary.md). Copy [Search record](assets/search-record.md) into this paper's literature folder (or `01-literature/` in a new workspace), then fill every field. Record the query, the access date, the inclusion rule, and the stop rule.
2. Check each source that will support a claim, a baseline, or a gap. Prefer available literature/citation MCP tools or web search to resolve identifiers (DOI, arXiv, PMID) and open the actual source before citing. Follow [Citation check](references/citation-check.md) and complete one [Citation checklist](assets/citation-checklist.md) per source. Record the identifier, the version, the venue, whether you opened the full text or only an abstract, and the retraction or correction status.
3. When screening more than 5–10 candidate papers or verifying a large citation list, delegate batches to isolated read-only subagents (if the runtime supports them) and return compact checklists to keep the main context window clean.
4. Synthesize only sources that passed that check. Follow [Evidence map](references/evidence-map.md). Group by design and outcome. Keep a reported result apart from speculation and from a later paraphrase.

## Limits you must keep

Write "Not found in this search" when the recorded queries and stop rule did not surface a topic. That sentence is not "never studied." Name the nearest work the search did find, or say that no included work was near.

Do not invent a citation. A suggested reference stays unchecked until its identifier opens on the work you mean. If you saw only an abstract or a snippet, the map says so, and numeric or methodological claims stay inside that text.

Return the filled search record, the citation checks for load-bearing sources, and the evidence map. Use this paper's bibliography style when it already has one.
