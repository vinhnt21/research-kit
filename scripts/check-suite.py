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
        "assets/claim-evidence-record.md",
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
    "skills/rk-academic-visualize/SKILL.md": "9a566e00dd842b04f2845e2fc419edcd5bdbccb5fe59f0a45df3948eaa6732fc",
    "skills/rk-academic-visualize/assets/two-pass-flow.tex": "5cefa1ce2ee72c353f00d24c24d3c690180913d2d0d2b732be561378a4e37853",
    "skills/rk-academic-visualize/evals/evals.json": "739bcefa33081a745a7c4d71cebb3b65f1c7ae5ef49ab8fb1b7ca0a7ac106bd7",
    "skills/rk-academic-visualize/references/illustration-guide.md": "eaa29bdf2eba69445e8b3e8166c6c480ecaca3a184762f9c68840b6e81b064b4",
    "skills/rk-academic-visualize/references/slide-plan.md": "529651612009deaaf15da3e42f578443f1e8a37a96cdc9583b7787fed38e34ec",
    "skills/rk-academic-visualize/references/style-guide.md": "b853c88d0c65f8bb848e435b9ed70c5621d64b67202f91c861da5db6b44f5e8e",
    "skills/rk-academic-visualize/references/visual-assets.md": "eb5013f9ad481392611d6b43203c3941fe217fe9f7000178c62b6e0c797b0e63",
    "skills/rk-academic-visualize/scripts/check-deck.py": "a63e091b7ec51823c1d77f306d57ff09415fabf1716cd55b22c3fabcf8fb9c5c",
    "skills/rk-academic-visualize/scripts/check-visual-plan.py": "feb50c104a50dfcebe5b375f1c10b2833de139bf9016ab54e107eddc1bea8849",
    "skills/rk-academic-visualize/scripts/inject-math.py": "752cde892c32aad0353c766027491fa217380d8fa648993f5f41262b566277d8",
    "skills/rk-academic-visualize/scripts/inject-morph.py": "fc7c8b7ed5a435b673bb6599082236691c52eecbd4f1fa18951aa9bd79c4ee95",
    "skills/rk-academic-visualize/scripts/sanitize-svg.py": "fb80c545ec6b0316e3829879a593e4f59bc97eb3c77ad6ff56fc336ff05f8e8e",
    "skills/rk-academic-visualize/scripts/tests/test_check_deck.py": "0adba267aba0a522b13aff7d013b28336f6e18171e39cd43794565047665d036",
    "skills/rk-academic-visualize/scripts/tests/test_check_visual_plan.py": "88e3ab6bd00829c076fdccf1ffc7c7099255b4ba440a0f585a39ebfb171df20f",
    "skills/rk-academic-visualize/scripts/tests/test_inject_math.py": "24e2318090a969a38af6a43e843e95acf531ca21c7d5dce0d2ddefaf4a7fb637",
    "skills/rk-academic-visualize/scripts/tests/test_inject_morph.py": "2807a2e57be003c96006aeb56fcbaa4fb0a7977e11eff7fb40f0baec2059c0ef",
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
            if path.is_file()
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
