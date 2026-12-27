# Visual assets for academic slides and figures

Choose a visual for the claim before looking for a file. Data calls for a chart from the underlying values; a process or trust boundary calls for an editable or code-generated diagram; a real specimen or device calls for a verified photograph or specialist illustration. A concise definition, equation, caveat, or conclusion may remain text-only with a reason in `slide-plan.json`.

## Pictograms make diagrams readable

A diagram made only of labelled boxes reads as text. Give each block of a pipeline, architecture, or comparison a pictogram that names its role (dataset, model, GPU, researcher, trust boundary, result), then shorten the label to two to four words. The icon carries recognition; the label carries the exact term. Icons distinguish components, actions, and states; do not add them to equations, caveats, or data charts, and do not add one purely as ornament. [figure-constraints.md](figure-constraints.md) §3 and §4 set the binding rules for icons and wording.

Use one pictogram per block and the same size for every pictogram at one level of a figure. Record the icons a slide uses in `visual.pictograms` (concept keys such as `["dataset", "ai-model"]`) or `visual.asset_ids`, so `check-visual-plan.py --require-pictogram` can reject diagrams that are still only boxes of text. A diagram whose blocks are all equations or code records a `visual.pictogram_reason` instead.

## Icon libraries

[icon-sources.json](icon-sources.json) pins six open icon libraries to exact npm releases and maps about fifty academic concepts to two to six candidates each. Every pinned path was fetched successfully on the date in its `verified` field.

| Key | Library | License | Strength | Styles (language) |
| --- | --- | --- | --- | --- |
| `phosphor` | Phosphor | MIT | Education, AI, office, files; six weights of one drawing | `regular` (line), `duotone`, `fill` (accent) |
| `tabler` | Tabler | MIT | Computing, process, security; over 5000 icons | `outline` (line), `filled` (accent) |
| `lucide` | Lucide | ISC | Minimal strokes that stay sharp when small | `default` (line) |
| `iconoir` | Iconoir | MIT | Science and engineering, even thin strokes | `regular` (line), `solid` (accent) |
| `material` | Material Symbols | Apache-2.0 | Widest coverage, devices and science | `outlined`, `rounded` (line) |
| `bootstrap` | Bootstrap Icons | MIT | UI and hardware basics | `default` (line) |

Choose by concept, not by library: run `python3 scripts/icon-url.py --concept dataset --language line` and take the candidate that reads clearest at the final size. Mixing libraries in one figure is expected; harmonize them as below. For biology and medicine, the specialist sources in the next table still apply.

| Source | Best use | Acquisition rule |
| --- | --- | --- |
| [BioIcons](https://github.com/duerrsimon/bioicons#credits) | Biology and laboratory objects | License and credit vary by icon. Read the item's metadata; the repository's code license does not cover every image. |
| [NIH BioArt](https://bioart.niaid.nih.gov/terms) | Biomedical and scientific objects | Check the individual entry and its license. Place the required credit directly below the image. |
| [Servier Medical Art](https://smart.servier.com/terms-of-use/) | Medical illustrations | Verify that the selected file is in the CC BY 4.0 medical-image library; credit creator, source, license, and changes. |
| [SciDraw](https://scidraw.io/licensing) | Specialist scientific drawings | Check the specific item's author and license before reuse. |
| [Wikimedia Commons](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia) | Real photographs and context | Use the individual file page for author, license, version, and required attribution. |

Do not build an automatic search, download, or bundled library around [unDraw](https://undraw.co/license); its terms restrict those integrations. Recheck source terms when acquiring a specialist item, because licenses and item pages can change.

Use AI-generated imagery only for a clearly conceptual, non-data metaphor when the destination's policy permits it. Record the provider, prompt/reference, date, and changes in the ledger. Do not synthesize specimen photos, experimental results, charts, or a scientific mechanism that the sources do not establish.

## Harmonize icons from several libraries

`register-icon.py` makes icons from different libraries read as one set. It and the figure must follow the same rules:

1. **One visual language per figure or deck.** Pick `line` (outline icons) or `accent` (duotone, filled, or line icons on a tinted badge) and keep every icon in it. `icon-url.py --language` filters candidates.
2. **One stroke weight.** Stroke icons are rescaled to the same visual width on a 24-unit grid (default 1.5, `--stroke`). Phosphor, Iconoir, and Bootstrap Icons draw at about 1.5; Tabler, Lucide, and Material Symbols at about 2. Use `--stroke 2` when the figure is mostly Material Symbols.
3. **One frame.** Every icon is written at the same size (`--size`), whatever its source `viewBox` (24, 16, 256, or Material's `0 -960 960 960`).
4. **Badge for accent.** `--badge #E6EEF8` places a line icon on a rounded, lightly tinted square, so it matches duotone icons without gradients or shadows.
5. **Palette color.** `currentColor` and missing fills become one palette color (`--color`, default `#123B70`); use at most two semantic accent colors from the style guide.
6. **Contact sheet before use.** Run `register-icon.py sheet` on the chosen icons and inspect the PNG for uneven weight, optical size, or meaning lost in grayscale.

## Acquisition: scripts stay offline, the agent fetches

Scripts in this skill never call a network API. Release-pinned npm file paths are immutable once published, so they are the only URLs the configuration holds.

1. Match the icon to a `visual.purpose` and a source-backed claim. Reject an attractive file with no explanatory role.
2. Print candidate URLs: `python3 scripts/icon-url.py --concept <concept>` or `python3 scripts/icon-url.py <library> <name> --style <style>`. Each record lists the jsDelivr URL, then the unpkg mirror of the same npm file.
3. Fetch the file yourself with the runtime's fetch tool or `curl` over HTTPS, without credentials or cookies, into a download folder beside the deck. If the first mirror fails, try the next; if both fail, take the next candidate for the same concept from another library; only then fall back to a native shape and record the reason. Never fetch a `latest`, branch, or search URL.
4. Register it offline:

   ```bash
   python3 scripts/register-icon.py register downloads/database.svg \
     --library tabler --name database --source-url <URL actually used> \
     --out-dir assets --ledger visual-ledger.json --slides 4 --badge "#E6EEF8"
   ```

   The script sanitizes the raw file (rejecting active content, DTD/entities, unknown elements, event attributes, and external resources), harmonizes it, re-sanitizes the result, renders a PNG with the first available local renderer (`rsvg-convert`, `resvg`, `inkscape`, `magick`, `cairosvg`, or headless Chrome/Chromium), and writes the ledger entry with hashes. Use `--figure "Figure 2"` instead of `--slides` for a paper figure. Exit code 2 means the PNG was not rendered; render the sanitized SVG with another available tool, or mark the asset unverified and use a native shape. A sandboxed runtime may block headless Chrome; report that rather than inserting raw SVG.
5. Inline the sanitized SVG in an SVG or HTML figure, or insert the PNG with `python-pptx`. When nesting it, keep the root `viewBox`, `fill`, `stroke`, and `stroke-width` attributes; without them a line icon renders as a solid black shape. Retain raw, sanitized, and rendered files for audit; cache only files actually selected.
6. Show no credit for the six pinned libraries: not in the figure, its caption, the slide, or a credits slide. Their MIT, ISC, and Apache-2.0 terms ask that the license notice stay with copies of the files, so keep the ledger, or a comment in the figure source, beside the assets. When the raw or sanitized icon files themselves are redistributed, include the library's license file in that folder.
7. A specialist asset under another license follows its own terms. CC BY needs a visible credit, and NIH BioArt requires it directly below the image. Record that text in `credit_line` and verify it in the exported PDF. Prefer a pinned icon when it shows the object well enough.

To raise a pinned version, edit only `icon-sources.json`, fetch one icon per changed style from each mirror, and update its `verified` date.

## Visual ledger contract

Save `visual-ledger.json` beside the deck when external assets are used. The linter expects an `assets` array. Each entry has a unique `asset_id`; `slide_numbers` are one-based plan positions. Paths are relative to the ledger directory, and the SHA-256 is of the file at `local_path`. Keep other retained raw/sanitized/rendered files in the same deck output and list their hashes in `derivatives` when applicable. `register-icon.py` writes this shape, plus an `icon` object naming the library, style, name, and language.

```json
{
  "assets": [
    {
      "asset_id": "tabler-shield",
      "slide_numbers": [4],
      "source_url": "https://cdn.jsdelivr.net/npm/@tabler/icons@<version>/icons/outline/shield.svg",
      "creator": "Tabler Icons",
      "license": "MIT",
      "license_url": "https://cdn.jsdelivr.net/npm/@tabler/icons@<version>/LICENSE",
      "version_or_accessed": "@tabler/icons@<version>",
      "changes": "recolored to #123B70; stroke width normalized to 1.5 on a 24-unit grid",
      "visible_credit": false,
      "local_path": "assets/raw/shield.svg",
      "sha256": "64 lowercase hexadecimal characters",
      "format": "svg",
      "derivatives": [
        {"role": "sanitized", "local_path": "assets/sanitized/shield.svg", "sha256": "64 lowercase hexadecimal characters"},
        {"role": "rendered", "local_path": "assets/rendered/shield.png", "sha256": "64 lowercase hexadecimal characters", "renderer": "name and version"}
      ]
    }
  ]
}
```

`credit_line` is required for any license other than MIT, ISC, or Apache-2.0. The example is a shape guide, not a downloadable asset record; replace placeholders with the fetched version and measured hashes. Add `provider`, `prompt_or_reference`, `generated_at`, and `destination_policy` for an AI conceptual image. If an asset is omitted after review, remove its `asset_id` from the slide plan and do not imply it appeared in the deck.

Run `python3 scripts/check-visual-plan.py <slide-plan.json> [visual-ledger.json] --require-visual --require-pictogram` on a new deck. The linter checks plan and provenance fields, requires npm CDN URLs to pin a numeric release, and fails when a diagram declares neither a pictogram nor a reason; it cannot determine whether the graphic communicates the science. Render and inspect the final PDF for that judgment, including grayscale and any credit a specialist asset requires. Older plans can run without `--require-visual`.
