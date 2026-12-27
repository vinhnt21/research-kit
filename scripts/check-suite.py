#!/usr/bin/env python3
"""Check the suite inventory, metadata, links, and pinned package hashes."""

import hashlib
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

ACTIVE_PAPER = """## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.
"""

ALLOWED = {
    "rk-survey": [
        "SKILL.md",
        "references/search-boundary.md",
        "references/citation-check.md",
        "references/evidence-map.md",
        "assets/search-record.md",
        "assets/citation-checklist.md",
    ],
    "rk-idea": [
        "SKILL.md",
        "references/framing.md",
        "references/hypothesis-quality.md",
        "references/rivals-and-falsification.md",
        "references/biases-and-fallacies.md",
        "assets/hypothesis-record.md",
        "assets/rival-matrix.md",
    ],
    "rk-method": [
        "SKILL.md",
        "references/design-choice.md",
        "references/power-and-precision.md",
        "references/feasibility-and-freeze.md",
        "assets/method-plan.md",
    ],
    "rk-data": [
        "SKILL.md",
        "references/inspect.md",
        "references/test-choice.md",
        "references/figures.md",
        "references/anomalies-and-rerun.md",
        "assets/analysis-record.md",
    ],
    "rk-write": [
        "SKILL.md",
        "references/claim-evidence.md",
        "references/section-roles.md",
        "references/paragraph-flow.md",
        "references/review-and-response.md",
        "references/writing-style.md",
        "assets/claim-evidence-record.md",
        "scripts/check-prose.py",
        "scripts/tests/test_check_prose.py",
    ],
    "rk-explain": [
        "SKILL.md",
        "references/page-structure.md",
        "references/explanation-style.md",
        "assets/explain-record.md",
        "assets/explainer-template.html",
        "assets/example/content.html",
        "assets/example/labs.js",
        "assets/example/figures/overview.svg",
        "assets/example/figures/counts.svg",
        "assets/example/figures/results.svg",
        "scripts/build-page.py",
        "scripts/check-page.py",
        "scripts/tests/test_explain_page.py",
    ],
    "rk-report": [
        "SKILL.md",
        "references/report-gate.md",
        "assets/report-record.md",
    ],
    "rk-quantum": [
        "SKILL.md",
        "references/model-checks.md",
        "references/execution-boundary.md",
        "assets/quantum-run-record.md",
    ],
    "rk-ai": [
        "SKILL.md",
        "references/leakage-and-splits.md",
        "references/evaluation.md",
        "assets/ml-eval-record.md",
    ],
}

BANNED = (
    "API_KEY",
    "x-api-key",
    ".env",
    "inspect_runtime",
    "QiskitRuntimeService",
    "rk-scikit-learn",
    "sequence_inspector",
    "image_inspector",
    "h5py",
    "mpl.colors",
    "import matplotlib",
    "QuantumCircuit",
    "RandomForestClassifier",
)

RUN_LINE = re.compile(
    r"(?<![\w-])(?:curl|wget|git|gh)(?![\w-])|pip install|uv pip install|uv tool install|Task\("
)
LINK = re.compile(r"\]\(([^)]+)\)")
NAME_FIELD = re.compile(r"^name:\s*(\S+)\s*$", re.M)
DESCRIPTION = re.compile(r'^description:\s*"(.*)"\s*$', re.M)

NETWORK_HASH = "facf8fe8f747e4cb71bc18e0487af6fc1a89ddc9e98ce6f30a1dff523abd8c65"
VISUALIZE = {
    "skills/rk-academic-visualize/SKILL.md": "5a775d28f863f37065331e52ea71409b4de1be51c02667ff554d05c4bed1a8c9",
    "skills/rk-academic-visualize/assets/icon-led-flow.svg": "dc79e60ec8db0d739519436e522d63c96d63c9fb8eadb2b5f6037eeda33d42c9",
    "skills/rk-academic-visualize/assets/two-pass-flow.tex": "5cefa1ce2ee72c353f00d24c24d3c690180913d2d0d2b732be561378a4e37853",
    "skills/rk-academic-visualize/evals/evals.json": "627c3492e1c8981f72bfac88a36a9b92aef0c9368c934bb12eca6038b8359bad",
    "skills/rk-academic-visualize/references/figure-constraints.md": "a8614f7bb99f4e4a388a5d8538263e11f7bbf91488f4a98ca69f5e95eead3b3f",
    "skills/rk-academic-visualize/references/icon-sources.json": "bf3ec33b1562b2a48443014c064db28621a1bd30905488d2d5dbc22e777fb5e0",
    "skills/rk-academic-visualize/references/illustration-guide.md": "03ffaf10024609d49775b0e98c046d991fcc391cb680d27b3eead9802d56d449",
    "skills/rk-academic-visualize/references/slide-plan.md": "dd6ebe853e99166108440deaa62ae78345c8c41e27188eb4d2c7b7ff562369ec",
    "skills/rk-academic-visualize/references/style-guide.md": "1f93a61c451ec688b6d3567758f8d353c28efb1c3b9a9a3512debb7cd634a1ac",
    "skills/rk-academic-visualize/references/visual-assets.md": "5b7c229a100482fee10289fe803d63f8df1bcbd985e1f15ad0a8af71e7e1f5d0",
    "skills/rk-academic-visualize/scripts/check-deck.py": "4194bab04d708749055422397426aec50f5ceac5b34097ee73e2f9a9dabae206",
    "skills/rk-academic-visualize/scripts/check-svg-layout.py": "664ab5104ba7bbe5a6f0d28f83d04fdc3e2679958462b28526fb6c4d441559c1",
    "skills/rk-academic-visualize/scripts/check-visual-plan.py": "6e25017a2ec97756a787626788619637feffb18cb07336b41f5cd5aeb093e3a8",
    "skills/rk-academic-visualize/scripts/icon-url.py": "ae6caed51750452574b3c0230b99ba4fa389f45c67a1f01e6bf3641eb6224dd9",
    "skills/rk-academic-visualize/scripts/inject-math.py": "752cde892c32aad0353c766027491fa217380d8fa648993f5f41262b566277d8",
    "skills/rk-academic-visualize/scripts/inject-morph.py": "fc7c8b7ed5a435b673bb6599082236691c52eecbd4f1fa18951aa9bd79c4ee95",
    "skills/rk-academic-visualize/scripts/register-icon.py": "3ed5ee22354fc774be64385542d0d167c4e553a2c46f6d2641cd064aab68e152",
    "skills/rk-academic-visualize/scripts/sanitize-svg.py": "fb80c545ec6b0316e3829879a593e4f59bc97eb3c77ad6ff56fc336ff05f8e8e",
    "skills/rk-academic-visualize/scripts/tests/test_check_deck.py": "8a3cdac5569ec0fc29f002bd66e60a051c52a0eec6f1172e5eeb1fe0cccf6f71",
    "skills/rk-academic-visualize/scripts/tests/test_check_svg_layout.py": "b7ebcc9fb30afc41e5d85500852bd348c25b4dc38c5303cfbdf64737ab16dbdc",
    "skills/rk-academic-visualize/scripts/tests/test_check_visual_plan.py": "b867de5d893f3abfbf1f824a7e26bcce92fe22a9032f562f0692549706d92a3b",
    "skills/rk-academic-visualize/scripts/tests/test_icon_url.py": "e2ee9dde592d1c93f14184d24b99c18690625558c4a2d09f1dd540ef9c0d42d1",
    "skills/rk-academic-visualize/scripts/tests/test_inject_math.py": "24e2318090a969a38af6a43e843e95acf531ca21c7d5dce0d2ddefaf4a7fb637",
    "skills/rk-academic-visualize/scripts/tests/test_inject_morph.py": "2807a2e57be003c96006aeb56fcbaa4fb0a7977e11eff7fb40f0baec2059c0ef",
    "skills/rk-academic-visualize/scripts/tests/test_register_icon.py": "0f062a996e928c374c8849720567f02e70a73a035dc2348d7e37d72a59eb8762",
    "skills/rk-academic-visualize/scripts/tests/test_sanitize_svg.py": "d9a65c999920a82ee06dadc6be9780d054f3c3442fa7a512474b5eb733716b15",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors = []
    for name, expected in ALLOWED.items():
        directory = ROOT / "skills" / name
        actual = sorted(
            path.relative_to(directory).as_posix()
            for path in directory.rglob("*")
            if path.is_file() and "__pycache__" not in path.parts
        )
        if actual != sorted(expected):
            errors.append(f"{name}: files {actual}")
            continue
        skill = (directory / "SKILL.md").read_text()
        frontmatter = skill.split("---", 2)[1]
        found = NAME_FIELD.search(frontmatter)
        if found is None or found.group(1) != name:
            errors.append(f"{name}: name field {found.group(1) if found else None}")
        if "license: Apache-2.0" not in frontmatter:
            errors.append(f"{name}: license")
        description = DESCRIPTION.search(frontmatter)
        if description is None or not 1 <= len(description.group(1)) <= 1024:
            errors.append(f"{name}: description length")
        if ACTIVE_PAPER not in skill:
            errors.append(f"{name}: Active paper block")
        blob = "\n".join((directory / rel).read_text() for rel in expected)
        for token in BANNED:
            if token in blob:
                errors.append(f"{name}: banned {token}")
        for line in blob.splitlines():
            stripped = line.strip()
            if stripped.startswith(("Do not", "Never", "Drop")):
                continue
            if RUN_LINE.search(line):
                errors.append(f"{name}: run instruction: {stripped[:120]}")
                break
        for path in directory.rglob("*.md"):
            for match in LINK.findall(path.read_text()):
                target = match.split()[0].split("#", 1)[0]
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if ".." in Path(target).parts:
                    errors.append(f"{path}: parent link {target}")
                    continue
                if not (path.parent / target).is_file():
                    errors.append(f"{path}: missing link {target}")

    network = ROOT / "skills" / "rk-quantum-network"
    network_files = [path for path in network.rglob("*") if path.is_file()]
    if [path.name for path in network_files] != ["SKILL.md"]:
        errors.append("rk-quantum-network: expected only SKILL.md")
    elif sha256(network / "SKILL.md") != NETWORK_HASH:
        errors.append("rk-quantum-network: hash mismatch")

    visualize = ROOT / "skills" / "rk-academic-visualize"
    found_visualize = {
        path.relative_to(ROOT).as_posix()
        for path in visualize.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    }
    if found_visualize != set(VISUALIZE):
        errors.append(f"academic visualize files: {sorted(found_visualize)}")
    for rel, digest in VISUALIZE.items():
        path = ROOT / rel
        if path.is_file() and sha256(path) != digest:
            errors.append(f"hash mismatch {rel}")

    for document in (ROOT / "README.md", ROOT / "README.vi.md"):
        text = document.read_text()
        for token in (*ALLOWED, "rk-quantum-network", "skills/rk-academic-visualize"):
            if token not in text:
                errors.append(f"{document.name}: missing {token}")

    if errors:
        for error in errors:
            print("ERROR:", error, file=sys.stderr)
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
