# Slide plan contract

Draft `slide-plan.json` before building slides and save it beside the output deck (PPTX or HTML). The plan governs narrative pacing, flipbook sequences, and visual-source provenance without forcing rigid boilerplate layouts.

## JSON shape

Top-level fields:
- `deck_type`: `research_talk` (or alias `conference_talk`), `lecture`, or `internal_report`. Older plans without `deck_type` default to `research_talk`.
- `format` *(optional)*: `pptx` (default) or `html`.
- `slides`: ordered array of slide objects.

Each slide object uses:

| Key | Meaning |
| --- | --- |
| `kind` | One of `cover`, `toc`, `section`, `content`, `recap`, `conclusion`, `qa`. |
| `title` | Exact visible slide headline (claim-bearing for content slides). |
| `section` | Section name for `section`/`content`/`recap`/`conclusion` slides (or `null` when the deck has no formal sections); `null` for `cover`, `toc`, `qa`. |
| `ideas` | Optional array of 0–3 short visible phrases. Required (1–3) for text-led legacy slides; **may be empty (`[]`)** for `visual_only: true` slides or flipbook `sequence` slides where the diagram/visual carries the message. |
| `sections` | On `toc` slides only: ordered list of section names. **`toc` is optional** — omit it when a visual roadmap or direct opening works better. |
| `sequence` | *Optional.* Flipbook-motion metadata: `{"id": "pipeline-a", "step": 2, "total": 5}` for consecutive slides animating one idea or pipeline. Consecutive slides sharing `sequence.id` receive Morph (`pptx`) or `data-auto-animate` (`html`). |
| `visual_only` | *Optional boolean.* Set `true` when the slide communicates primarily through a figure, chart, diagram, or flipbook frame without separate prose bullets. |
| `visual` | For every new `content` or `recap` slide, record the visual decision (`diagram`, `chart`, `table`, `icon`, `image`, `illustration`, `equation`, `code`, `mockup`, or `none`). For diagrams, `visual.pictograms` lists the concept keys or icon names the slide shows, such as `["dataset", "ai-model"]`. |

Example (Harvard CS flipbook sequence + flexible structure):

```json
{
  "deck_type": "lecture",
  "format": "pptx",
  "slides": [
    {"kind": "cover", "title": "How an AI Agent Runs a Loop", "section": null, "ideas": []},
    {"kind": "content", "title": "Five stages from prompt to verified file", "section": "Overview", "ideas": [], "visual_only": true,
     "visual": {"type": "diagram", "purpose": "Visual roadmap replacing a text TOC", "source": "source-ledger:agenda"}},
    {"kind": "section", "title": "The Agent Loop", "section": "The Agent Loop", "ideas": []},
    {"kind": "content", "title": "Start from a bounded user task", "section": "The Agent Loop", "ideas": [], "visual_only": true,
     "sequence": {"id": "agent-loop", "step": 1, "total": 3},
     "visual": {"type": "diagram", "purpose": "Show step 1 of the agent loop", "source": "source-ledger:loop-1", "pictograms": ["researcher", "agent"]}},
    {"kind": "content", "title": "The model proposes a tool call", "section": "The Agent Loop", "ideas": [], "visual_only": true,
     "sequence": {"id": "agent-loop", "step": 2, "total": 3},
     "visual": {"type": "diagram", "purpose": "Add tool proposal state to anchored loop", "source": "source-ledger:loop-2", "pictograms": ["researcher", "agent", "terminal"]}},
    {"kind": "content", "title": "The harness checks permissions and executes", "section": "The Agent Loop", "ideas": [], "visual_only": true,
     "sequence": {"id": "agent-loop", "step": 3, "total": 3},
     "visual": {"type": "diagram", "purpose": "Complete loop with execution and result return", "source": "source-ledger:loop-3", "pictograms": ["researcher", "agent", "terminal", "trust-boundary"]}},
    {"kind": "conclusion", "title": "Key takeaways", "section": "The Agent Loop", "ideas": ["LLM proposes; harness executes", "Verify outputs before citing"]},
    {"kind": "qa", "title": "Questions?", "section": null, "ideas": []}
  ]
}
```

## Visual decision rules

- Set `visual.type` to `diagram`, `chart`, `table`, `icon`, `image`, `illustration`, `equation`, `code`, `mockup`, or `none`.
- Non-`none` visuals require a one-sentence `purpose` and a `source` pointing to a source-ledger claim, data file, or code location.
- Add `asset_ids` only for externally acquired files; every ID must resolve in `visual-ledger.json`.
- For `diagram`, `illustration`, and `mockup` slides, give each block a pictogram and list it in `pictograms` (or `asset_ids`); `--require-pictogram` fails when neither is present. When every block is an equation or code, give `pictogram_reason` instead.
- For `none`, provide a concrete `reason` (e.g., "Two short caveats are clearer as text").
- When `toc` is present, its section names must match the deck's `section` dividers in order. When `toc` is omitted, sections stay flexible.
- `qa` (if present) must be the final slide; it may include a short optional resource/contact note in addition to the Q&A headline.

## Verification

Run after building PPTX decks:

```bash
python3 scripts/check-deck.py <deck.pptx> <slide-plan.json>
python3 scripts/check-visual-plan.py <slide-plan.json> [visual-ledger.json] --require-visual --require-pictogram
```

Then export to PDF/PNG and visually inspect every slide for overlaps, contrast, and content accuracy.
