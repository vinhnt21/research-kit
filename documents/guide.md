# Research Kit: The Comprehensive Operational Guide & Skills Handbook

**A complete, end-to-end practical guide for conducting empirical, reproducible scientific research with AI coding and research agents using Research Kit.**

---

## Table of Contents

1. [Lifecycle Management: Prerequisites, Installation, Updating & Uninstallation](#1-lifecycle-management-prerequisites-installation-updating--uninstallation)
   - [1.1 System Prerequisites & Toolchain Setup](#11-system-prerequisites--toolchain-setup)
   - [1.2 Installation Methods](#12-installation-methods)
   - [1.3 Updating Skills](#13-updating-skills)
   - [1.4 Uninstallation & Clean Reset](#14-uninstallation--clean-reset)
   - [1.5 Integrity Verification & Health Check](#15-integrity-verification--health-check)
   - [1.6 Agent Cache & Session Reloading](#16-agent-cache--session-reloading)
2. [Multiple Papers in One Repo & Evidence Boundaries](#2-multiple-papers-in-one-repo--evidence-boundaries)
   - [2.1 Directory Blueprint](#21-directory-blueprint)
   - [2.2 Active Paper Resolution Protocol](#22-active-paper-resolution-protocol)
   - [2.3 Audited Read-Only Literature Shelf](#23-audited-read-only-literature-shelf)
   - [2.4 Working Language](#24-working-language)
3. [Per-Skill Operational Reference (11 Skills)](#3-per-skill-operational-reference-11-skills)
   - [Part 1: The 6-Stage Core Paper Pipeline](#part-1-the-6-stage-core-paper-pipeline)
     - [01. rk-survey: Literature Survey & Provenance](#01-rk-survey-literature-survey--provenance)
     - [02. rk-idea: Hypothesis & Rival Falsification](#02-rk-idea-hypothesis--rival-falsification)
     - [03. rk-method: Methodology & Protocol Freeze](#03-rk-method-methodology--protocol-freeze)
     - [04. rk-data: Raw Data & Rerun Verification](#04-rk-data-raw-data--rerun-verification)
     - [05. rk-write: Structured Manuscript Drafting](#05-rk-write-structured-manuscript-drafting)
     - [06. rk-report: Dissemination & Progress Debriefs](#06-rk-report-dissemination--progress-debriefs)
   - [Part 2: The 5 Specialist Extensions](#part-2-the-5-specialist-extensions)
     - [07. rk-quantum: Quantum Computing Simulation](#07-rk-quantum-quantum-computing-simulation)
     - [08. rk-quantum-network: Quantum Network Protocols](#08-rk-quantum-network-quantum-network-protocols)
     - [09. rk-ai: Machine Learning Evaluation & Integrity](#09-rk-ai-machine-learning-evaluation--integrity)
     - [10. rk-academic-visualize: Scientific Figures & Presentations](#10-rk-academic-visualize-scientific-figures--presentations)
     - [11. rk-explain: Paper Explainer Page](#11-rk-explain-paper-explainer-page)
4. [End-to-End Scientific Playbook (From Idea to Publication)](#4-end-to-end-scientific-playbook-from-idea-to-publication)
5. [Quick Decision Matrix & Prompt Cheatsheet](#5-quick-decision-matrix--prompt-cheatsheet)
6. [Anti-Patterns & Critical Safeguards](#6-anti-patterns--critical-safeguards)

---

## 1. Lifecycle Management: Prerequisites, Installation, Updating & Uninstallation

Research Kit strictly complies with the [Agent Skills specification](https://agentskills.io/specification). Skills are pure procedural Markdown instructions—designed as reproducible standard operating procedures supported by focused, auditable CLI utilities, with zero background daemons or brittle session hooks.

### 1.1 System Prerequisites & Toolchain Setup

Core Markdown SOPs need only a compatible agent. Verification, slide math, and figure rendering use the tools relevant to that task:

| Tool | Minimum Version | Purpose | Necessity |
|---|---|---|---|
| **Python** | 3.9+ | Test suites, OOXML inspection, slide linting, suite hash verification | **Required for these checks** (standard library: `xml.etree`, `zipfile`, `hashlib`, `unittest`; zero pip dependencies) |
| **Pandoc** | 3.0+ | Compiles LaTeX mathematical formulas into native PowerPoint OMML (`a14:m`) or MathML | **Required** for `rk-academic-visualize` math injection (`inject-math.py`) and `rk-explain` pages with formulas |
| **LaTeX / TikZ** | TeX Live 2022+ / MacTeX | Compiles `.tex` TikZ source to vector PDF | **Required for local TikZ rendering**, optional for core SOPs |
| **Figure renderer & image viewer** | Format-dependent | Rasterize PDF; render Mermaid/SVG; open raster images for visual inspection | **Required for verified figures** (e.g. Ghostscript/Poppler, Mermaid renderer, browser/vector renderer); optional for core SOPs |
| **Git** | 2.30+ | Workspace and version tracking | **Required** |
| **PowerPoint / Office** | 2010+ | Viewing and natively editing rendered OMML equations | **Optional** (equations remain editable in modern Office/Word/PowerPoint) |

#### Environment Verification Commands
```bash
# Verify Python version and cryptographic suite check
python3 --version
python3 scripts/check-suite.py

# Verify Pandoc availability for math injection
pandoc --version

# Run the figure, prose, and explainer test suites
python3 -m unittest discover skills/rk-academic-visualize/scripts/tests
python3 -m unittest discover skills/rk-write/scripts/tests
python3 -m unittest discover skills/rk-explain/scripts/tests
```

For figure work, discover the installed native renderer and PDF rasterizer with `command -v pdflatex`, `command -v xelatex`, `command -v gs`, or `command -v pdftoppm`. Run this TikZ example from the repository root when `pdflatex` and Ghostscript are available:

```bash
mkdir -p figure-output
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=figure-output skills/rk-academic-visualize/assets/two-pass-flow.tex
gs -dSAFER -dNOPAUSE -dBATCH -sDEVICE=pngalpha -r300 -sOutputFile=figure-output/two-pass-flow.png figure-output/two-pass-flow.pdf
```

Then open `figure-output/two-pass-flow.png` with the agent's image-viewing capability. Mermaid needs its own renderer (for example an installed CLI: `mmdc -i figure.mmd -o figure.png`); SVG needs a browser/vector renderer that exports a raster image. Follow the [illustration guide](../skills/rk-academic-visualize/references/illustration-guide.md) for alternatives and the visual inspection checklist. These tools are task-specific; core SOPs add no mandatory dependencies.

### 1.2 Installation Methods

#### Method A: Skills CLI (Recommended by Vercel Labs)
The official Skills CLI manages skills in standard agent environments with automatic detection:
```bash
# Install the complete 11-skill suite from GitHub
npx skills add vinhnt21/research-kit

# Or install a specific individual skill
npx skills add vinhnt21/research-kit --skill rk-ai
```

> [!NOTE]
> **Antigravity Scope Note**:
> - **Workspace Scope (Recommended)**: Running `npx skills add vinhnt21/research-kit` inside your project root installs skills into `.agents/skills/`, which Antigravity automatically discovers for that workspace.
> - **Global Scope**: Do **not** use `npx skills add -g` for Antigravity. `npx skills` places global skills in `~/.agents/skills/`, but Google Antigravity IDE strictly discovers machine-global skills from `~/.gemini/config/skills/` (and CLI from `~/.gemini/antigravity/skills/`). For global Antigravity installation, use Method B with `--dir ~/.gemini/config/skills --all` or Method D (manual copy).

#### Method B: GitHub CLI (`gh skill` — v2.90.0+)
Native integration into AI agent profiles:
```bash
# Target Cursor IDE
gh skill install vinhnt21/research-kit --agent cursor

# Or target other supported environments:
gh skill install vinhnt21/research-kit --agent claude-code
gh skill install vinhnt21/research-kit --agent codex
gh skill install vinhnt21/research-kit --agent antigravity

# Antigravity IDE Global Scope:
gh skill install vinhnt21/research-kit --dir ~/.gemini/config/skills --all

# Optional scope: --scope user (default, global) or --scope project (local to repo)
```

#### Method C: Agent-Assisted Installation (Zero-Terminal via ZIP)
1. Download the repository archive: [`research-kit-main.zip`](https://github.com/vinhnt21/research-kit/archive/refs/heads/main.zip).
2. Prompt your agent (Cursor Composer, Claude Code, Codex, Antigravity):
   ```text
   Extract the downloaded research-kit-main.zip and copy all subdirectories from skills/rk-* into your skills directory (~/.cursor/skills/, ~/.claude/skills/, ~/.codex/skills/, or ~/.agents/skills/).
   ```

#### Method D: Manual Filesystem Clone
Clone the repository and copy the `skills/rk-*` directories directly into your target agent's configured path:
```bash
git clone https://github.com/vinhnt21/research-kit.git

# Cursor
cp -r research-kit/skills/rk-* ~/.cursor/skills/

# Claude Code
cp -r research-kit/skills/rk-* ~/.claude/skills/

# Codex
cp -r research-kit/skills/rk-* ${CODEX_HOME:-$HOME/.codex}/skills/

# Antigravity (Global IDE)
cp -r research-kit/skills/rk-* ~/.gemini/config/skills/

# Antigravity (Workspace Project)
cp -r research-kit/skills/rk-* .agents/skills/

# Universal Agent
cp -r research-kit/skills/rk-* ~/.agents/skills/
```

---

### 1.3 Updating Skills

When upstream skills receive improvements, bug fixes, or new empirical checks, refresh your local copies using the tool you originally installed with:

#### With Skills CLI (`npx skills`)
```bash
# Check and update all installed skills across all agents
npx skills update
# (Alias: npx skills upgrade)

# Unattended update (skips interactive confirmation prompts)
npx skills update -y

# Update a single skill specifically
npx skills update rk-survey
```

#### With GitHub CLI (`gh skill`)
```bash
# Preview changes before applying (Dry Run)
gh skill update --dry-run

# Update all installed skills
gh skill update --all

# Update only a specific skill
gh skill update rk-data
```

#### Manual Update (Git Pull)
If you installed manually via Git clone:
```bash
cd research-kit && git pull origin main
# Re-copy the updated skills to your agent's directory
cp -r skills/rk-* ~/.cursor/skills/  # Adjust for your agent
```

---

### 1.4 Uninstallation & Clean Reset

#### With Skills CLI
Skills CLI provides built-in removal commands:
```bash
# Interactive skill selection
npx skills remove

# Remove specific skills directly without prompt
npx skills remove rk-quantum rk-quantum-network -y

# Verify remaining installed skills
npx skills list
```

#### With GitHub CLI (`gh skill`)
> [!IMPORTANT]
> As of GitHub CLI v2.90+, `gh skill` does **not** yet have an official `gh skill remove` or `gh skill uninstall` command (tracked under GitHub CLI Issue #13706).
> 
> To remove skills installed via `gh skill`, follow the official maintainer guidance:
> 1. List the exact install locations:
>    ```bash
>    gh skill list --json name,path
>    ```
> 2. Delete the specific skill directory with your system's remove command:
>    ```bash
>    rm -rf <path_to_skill_folder>
>    ```

#### Manual Clean Removal
To remove all Research Kit skills completely from your agent:
```bash
# Cursor
rm -rf ~/.cursor/skills/rk-*

# Claude Code
rm -rf ~/.claude/skills/rk-*

# Codex
rm -rf ${CODEX_HOME:-$HOME/.codex}/skills/rk-*

# Antigravity / Universal
rm -rf ~/.agents/skills/rk-*
```

---

### 1.5 Integrity Verification & Health Check

Research Kit includes a deterministic test suite to verify skill integrity, frontmatter bounds, and local link graphs. Run this anytime after installing, updating, or editing skills:
```bash
python3 scripts/check-suite.py
```
A successful check will output:
```text
ok
```

---

### 1.6 Agent Cache & Session Reloading

Under the Agent Skills specification, agents parse `SKILL.md` frontmatter (`name` and `description`) **once during session initialization**.
* **After updating or deleting skills**, your active agent conversation may still retain the old instructions in memory.
* **Always restart your agent or open a fresh chat session** after updating or removing skills so the agent indexes the refreshed configuration cleanly.

---

## 2. Multiple Papers in One Repo & Evidence Boundaries

In scientific research, a single lab repository frequently hosts multiple concurrent investigations, sibling drafts, or exploratory experiments. Without clear evidence boundaries between papers in the same repo, AI agents routinely cause cross-contamination: citing draft numbers from an unrelated paper, confusing experimental baselines, or importing unverified claims.

### 2.1 Directory Blueprint

Research Kit establishes clear evidence boundaries:

```text
my-research-lab/                # Root Repository
├── AGENTS.md                   # Global lab conventions, coding standards, environment notes
├── literature/                 # Centralized Reference Library (AUDITED READ-ONLY)
│   ├── references.bib          # Universal verified BibTeX repository
│   └── pdfs/                   # Downloaded source preprints and PDFs
│
├── papers/                     # Independent, Partitioned Paper Workspaces
│   ├── 2026-vqe-optimization/  # [Active Paper 1]
│   │   ├── AGENTS.md           # Active Paper Declaration (Scope, Questions, Hypotheses)
│   │   ├── src/                # Dedicated experimental scripts for Paper 1
│   │   ├── data/               # Dedicated raw data & independent rerun verification logs
│   │   ├── figures/            # Generated publication figures for Paper 1
│   │   └── manuscript/         # LaTeX / Markdown manuscript source files
│   │
│   └── 2026-routing-protocol/  # [Active Paper 2] - Separate workspace in the same repo
│       ├── AGENTS.md           # Active Paper Declaration for Paper 2
│       ├── src/
│       ├── data/
│       ├── figures/
│       └── manuscript/
│
└── shared/                     # (Optional) Verified common math libraries or plotting utilities
```

### 2.2 Active Paper Resolution Protocol

Every Research Kit skill strictly enforces the **Active Paper Resolution Rule**:
1. **Resolution**: The agent must determine which paper is active from the user prompt, current working directory (`cwd`), or the local `AGENTS.md`.
2. **Ambiguity Check**: If multiple papers exist and the task involves writing, running code, or making scientific claims, the agent **must ask for clarification** before proceeding.
3. **Absolute Evidence Boundary**:
   - Files, scripts, and drafts in sibling paper directories in the same repo (`papers/2026-routing-protocol/`) are **strictly prohibited** from serving as baselines, citations, or evidence for `papers/2026-vqe-optimization/`.
   - Never copy uncommitted exploratory data across papers in the same repository.

### 2.3 Audited Read-Only Literature Shelf

The centralized `literature/` folder provides a shared repository of references, but:
- It is strictly **read-only**.
- Any reference retrieved from `literature/` must undergo independent provenance verification for the active paper's specific claims (via `rk-survey`).

### 2.4 Working Language

Skill files stay in English. That language is for the agent reading the procedure, not for the note it writes back.

The chat reply, questions, and internal notes use the language the user is writing in. If the paper's notes are already in one language, continue in that language. If the request does not show a language, or the chat and the notes disagree, ask before writing the note.

Write the note as you would say it to a colleague. Do not translate the skill sentence by sentence. Keep field names and terms the paper already uses. In Vietnamese, leave a research term in English when a Vietnamese word would be unclear or would mean something else (baseline, seed, preprint, leakage).

A manuscript, a figure label, and a slide stay in the language of that artifact. Ask before drafting the artifact when that language is not already clear.

---

## 3. Per-Skill Operational Reference (11 Skills)

### Part 1: The 6-Stage Core Paper Pipeline

```mermaid
flowchart LR
    S1["01. rk-survey<br>Literature & Pedigree"] --> S2["02. rk-idea<br>Hypothesis & Rivals"]
    S2 --> S3["03. rk-method<br>Protocol Freeze"]
    S3 --> S4["04. rk-data<br>Clean Rerun Check"]
    S4 --> S5["05. rk-write<br>Claim Alignment"]
    S5 --> S6["06. rk-report<br>Dissemination"]
```

---

#### 01. rk-survey: Literature Survey & Provenance
* **Location**: [`skills/rk-survey/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-survey/SKILL.md)
* **Stage**: Stage 01 (Survey & Prior Art)
* **Scope & Duty**: Systematic literature boundary specification, citation validation, retraction checking, and evidence mapping.
* **When to Use**:
  - Reviewing existing literature on a scientific topic.
  - Verifying if cited papers are genuine, published, and not hallucinated.
  - Creating an evidence map before formulating a new hypothesis.
* **When NOT to Use**:
  - Do NOT use for hypothesis ranking (use `rk-idea`).
  - Do NOT use for experimental protocol design (use `rk-method`).
  - Do NOT use for writing paper prose or introductions (use `rk-write`).
* **Input Prerequisites**: Active paper context, topic keywords, or reference files in `literature/references.bib`.
* **Output Artifacts**:
  - Filled search boundary record: `assets/search-record.md`
  - Per-paper citation checks: `assets/citation-checklist.md`
  - Grouped evidence map.
* **Mandatory Quality Gate**:
  - *Hard Stop*: Search boundary locked with explicit inclusion and stopping rules. Every load-bearing source must have verified DOI/venue/status. Zero hallucinated citations allowed.
* **Sample Trigger Prompts**:
  - **EN**: `"Run @rk-survey to map recent literature on quantum repeater placement. Complete a citation check on the top 5 baseline papers."`
  - **VI**: `"Dùng @rk-survey để khảo sát tài liệu về quantum repeater. Kiểm tra nguồn gốc và lập checklist trích dẫn cho 5 bài báo nền tảng."`
* **Companion References**:
  - [`references/search-boundary.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-survey/references/search-boundary.md)
  - [`references/citation-check.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-survey/references/citation-check.md)
  - [`references/evidence-map.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-survey/references/evidence-map.md)

---

#### 02. rk-idea: Hypothesis & Rival Falsification
* **Location**: [`skills/rk-idea/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-idea/SKILL.md)
* **Stage**: Stage 02 (Hypothesis Formulation)
* **Scope & Duty**: Research question framing, rival explanations matrix, falsification criteria, and cognitive bias audits.
* **When to Use**:
  - Brainstorming and refining scientific questions.
  - Subjecting ideas to adversarial stress-testing.
  - Deciding whether to proceed with an idea before allocating compute.
* **When NOT to Use**:
  - Do NOT use for searching literature (use `rk-survey`).
  - Do NOT use for writing code or benchmarks (use `rk-method` / `rk-ai`).
* **Input Prerequisites**: Evidence map or problem statement from `rk-survey`.
* **Output Artifacts**:
  - Hypothesis record: `assets/hypothesis-record.md`
  - Rival hypothesis matrix: `assets/rival-matrix.md`
  - Explicit Pursue / Kill decision log.
* **Mandatory Quality Gate**:
  - *Hard Stop*: Falsification criteria must be specified *before* running experiments. A clear Pursue / Kill decision matrix must be signed off.
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-idea to stress-test our hypothesis regarding neural network pruning efficiency against 3 rival baseline explanations."`
  - **VI**: `"Gọi @rk-idea để đánh giá giả thuyết về tối ưu hóa mạng nơ-ron và lập ma trận giả thuyết đối thủ kèm điều kiện bác bỏ."`
* **Companion References**:
  - [`references/framing.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-idea/references/framing.md)
  - [`references/hypothesis-quality.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-idea/references/hypothesis-quality.md)
  - [`references/rivals-and-falsification.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-idea/references/rivals-and-falsification.md)
  - [`references/biases-and-fallacies.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-idea/references/biases-and-fallacies.md)

---

#### 03. rk-method: Methodology & Protocol Freeze
* **Location**: [`skills/rk-method/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-method/SKILL.md)
* **Stage**: Stage 03 (Experimental Protocol)
* **Scope & Duty**: Experimental design, baseline selection, statistical power analysis, and compute budget calculation.
* **When to Use**:
  - Designing an experimental trial, benchmark, or simulation.
  - Establishing baseline comparison controls.
  - Freezing experimental protocol to prevent post-hoc p-hacking.
* **When NOT to Use**:
  - Do NOT use for analyzing experimental output data (use `rk-data`).
  - Do NOT use for writing paper abstracts or conclusions (use `rk-write`).
* **Input Prerequisites**: Validated hypothesis from `rk-idea`.
* **Output Artifacts**:
  - Method plan & freeze document: `assets/method-plan.md`
* **Mandatory Quality Gate**:
  - *Hard Stop*: Protocol Freeze. Experimental variables, statistical tests, metrics, and stopping criteria must be documented before executing scripts.
* **Sample Trigger Prompts**:
  - **EN**: `"Apply @rk-method to design the benchmark protocol for our routing algorithm. Calculate required sample size and freeze protocol."`
  - **VI**: `"Dùng @rk-method để thiết kế thí nghiệm benchmark thuật toán định tuyến, tính toán compute budget và đóng băng giao thức."`
* **Companion References**:
  - [`references/design-choice.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-method/references/design-choice.md)
  - [`references/power-and-precision.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-method/references/power-and-precision.md)
  - [`references/feasibility-and-freeze.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-method/references/feasibility-and-freeze.md)

---

#### 04. rk-data: Raw Data & Rerun Verification
* **Location**: [`skills/rk-data/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-data/SKILL.md)
* **Stage**: Stage 04 (Data Processing & Rerun)
* **Scope & Duty**: Raw data inspection, distribution sanity checks, hypothesis testing, anomaly diagnosis, and independent clean rerun verification.
* **When to Use**:
  - Inspecting raw CSV/HDF5/JSON experimental logs.
  - Running ANOVA, t-tests, Mann-Whitney U tests, or confidence interval calculations.
  - Diagnosing outliers and running clean data verification.
* **When NOT to Use**:
  - Do NOT use for modifying the frozen protocol (use `rk-method`).
  - Do NOT use for drafting paper text (use `rk-write`).
* **Input Prerequisites**: Frozen method plan (`method-plan.md`) and raw data files in `data/`.
* **Output Artifacts**:
  - Analysis record: `assets/analysis-record.md`
  - Rerun log verifying identical reproducibility from raw data.
  - Publication figures conforming to statistical visual standards.
* **Mandatory Quality Gate**:
  - *Hard Stop*: Mandatory fresh rerun check. No scientific claim or summary figure is accepted without an end-to-end execution log reproducing the values from raw data.
* **Sample Trigger Prompts**:
  - **EN**: `"Run @rk-data to inspect raw data in data/run-01/, test for statistical significance, and verify clean rerun reproducibility."`
  - **VI**: `"Gọi @rk-data để kiểm tra phân phối dữ liệu thô, thực hiện kiểm định thống kê và chạy rerun độc lập từ raw data."`
* **Companion References**:
  - [`references/inspect.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-data/references/inspect.md)
  - [`references/test-choice.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-data/references/test-choice.md)
  - [`references/figures.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-data/references/figures.md)
  - [`references/anomalies-and-rerun.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-data/references/anomalies-and-rerun.md)

---

#### 05. rk-write: Structured Manuscript Drafting
* **Location**: [`skills/rk-write/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-write/SKILL.md)
* **Stage**: Stage 05 (Manuscript Authoring)
* **Scope & Duty**: Structured academic paper writing, single-core-idea paragraph flow, claim-to-evidence alignment audit, reviewer rebuttal drafting.
* **Writing style**: Direct declarative prose. Each paragraph states its point and then gives the evidence. No direct or rhetorical question appears in prose, headings, or captions; a research question is written as an objective or a tested hypothesis. The [writing style reference](../skills/rk-write/references/writing-style.md) holds the eight rules, their sources, and rewrites in English and Vietnamese. Check a draft with `python3 skills/rk-write/scripts/check-prose.py <draft>`; questions are errors, and filler or long sentences are warnings to judge.
* **When to Use**:
  - Drafting Abstract, Introduction, Methods, Results, Discussion.
  - Reviewing manuscript drafts for claim-evidence consistency.
  - Writing formal rebuttals and point-by-point author responses to peer reviewers.
* **When NOT to Use**:
  - Do NOT use for data analysis or recalculating stats (use `rk-data`).
  - Do NOT use for making slides or executive briefings (use `rk-report`).
* **Input Prerequisites**: Verified data records (`analysis-record.md`), frozen method (`method-plan.md`), and checked citations (`search-record.md`).
* **Output Artifacts**:
  - Manuscript sections (`manuscript/*.tex` or `*.md`)
  - Claim-to-evidence audit log: `assets/claim-evidence-record.md`
  - Formal peer-review rebuttal responses.
* **Mandatory Quality Gate**:
  - *Hard Stop*: 100% claim-to-evidence audit. Every claim, number, and percentage in the manuscript must map directly to a verified rerun artifact or cited reference.
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-write to draft Section 4 (Results). Ensure each paragraph has exactly one core idea and audit claims against analysis-record.md."`
  - **VI**: `"Dùng @rk-write soạn thảo phần Kết quả (Results). Tuân thủ nguyên tắc 1 ý/đoạn và đối soát 100% số liệu so với bằng chứng thực nghiệm."`
* **Companion References**:
  - [`references/claim-evidence.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-write/references/claim-evidence.md)
  - [`references/section-roles.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-write/references/section-roles.md)
  - [`references/paragraph-flow.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-write/references/paragraph-flow.md)
  - [`references/review-and-response.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-write/references/review-and-response.md)

---

#### 06. rk-report: Dissemination & Progress Debriefs
* **Location**: [`skills/rk-report/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-report/SKILL.md)
* **Stage**: Stage 06 (Dissemination & Reporting)
* **Scope & Duty**: Lab meeting debriefs, executive summaries, defense presentations, and stakeholder reports.
* **When to Use**:
  - Preparing weekly research progress updates for lab directors or advisors.
  - Summarizing paper contributions for grant reports or executive stakeholders.
  - Creating presentation outlines for thesis defenses or conference talks.
* **When NOT to Use**:
  - Do NOT use for rendering TikZ or vector architecture figures (use `rk-academic-visualize`).
  - Do NOT use for ungrounded marketing claims.
* **Input Prerequisites**: Completed manuscript, analysis record, or milestone outcomes.
* **Output Artifacts**:
  - Progress debrief report: `assets/report-record.md`
  - Executive briefing document.
* **Mandatory Quality Gate**:
  - *Hard Stop*: Reporting gate strictly restricted to empirically verified results. Speculations must be explicitly labeled.
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-report to prepare a 2-page executive briefing for our lab meeting, summarizing validated findings and remaining milestones."`
  - **VI**: `"Gọi @rk-report lập báo cáo tiến độ tuần cho buổi họp lab, chỉ đưa vào các kết quả đã qua cổng kiểm chứng thực nghiệm."`
* **Companion References**:
  - [`references/report-gate.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-report/references/report-gate.md)

---

### Part 2: The 5 Specialist Extensions

---

#### 07. rk-quantum: Quantum Computing Simulation
* **Location**: [`skills/rk-quantum/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-quantum/SKILL.md)
* **Domain**: Quantum Algorithms & Simulation
* **Scope & Duty**: Hamiltonian modeling, circuit simulation, variational algorithms (VQE, QAOA), quantum state tomography.
* **Key Invariant**: **Local simulation by default**. Physical cloud QPU execution strictly requires explicit budget authorization from the researcher.
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-quantum to build a local statevector simulation of a 12-qubit Heisenberg Hamiltonian using Qiskit."`
  - **VI**: `"Dùng @rk-quantum để mô phỏng cục bộ thuật toán VQE cho phân tử LiH, ghi lại năng lượng trạng thái đáy."`

---

#### 08. rk-quantum-network: Quantum Network Protocols
* **Location**: [`skills/rk-quantum-network/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-quantum-network/SKILL.md)
* **Domain**: Quantum Networks & Distributed Systems
* **Scope & Duty**: Entanglement distribution, repeater memory management, routing protocols, Bell-state fidelity tracking.
* **Key Invariant**: State verification and fidelity threshold bounds must be verified before reporting routing throughput.
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-quantum-network to simulate entanglement swapping across a 5-node linear repeater chain and compute end-to-end fidelity."`
  - **VI**: `"Gọi @rk-quantum-network để mô phỏng giao thức định tuyến mạng lượng tử và đánh giá độ suy giảm fidelity qua repeater."`

---

#### 09. rk-ai: Machine Learning Evaluation & Integrity
* **Location**: [`skills/rk-ai/SKILL.md`](file:///Users/vinhnt/DATA/learning/research-skills/skills/rk-ai/SKILL.md)
* **Domain**: Artificial Intelligence & Machine Learning
* **Scope & Duty**: Strict train/validation/test splitting, data leakage audits, deterministic random seeds, baseline parity.
* **Key Invariant**: Zero data leakage. Any transformation or normalization must be fit strictly on training data alone.
* **Sample Trigger Prompts**:
  - **EN**: `"Run @rk-ai to audit our data preprocessing pipeline for temporal leakage and verify fixed seed reproducibility across 5 runs."`
  - **VI**: `"Dùng @rk-ai rà soát pipeline tiền xử lý để đảm bảo không bị data leakage giữa tập train/test và kiểm tra seed cố định."`

---

#### 10. rk-academic-visualize: Scientific Figures & Presentations
* **Location**: [`skills/rk-academic-visualize/SKILL.md`](../skills/rk-academic-visualize/SKILL.md)
* **Domain**: Academic Graphics & Slides
* **Visual examples**: The [development log](https://research-kit.vinhnguyenthanh.com/roadmap#figure-layout) shows the rendered `two-pass-flow.tex` and a user-provided PowerPoint screenshot demonstrating native equation editing. Click a thumbnail to view the full image inside the page; scroll if needed, then close with the button or Esc.
* **Scope & Duty**: Scientific figures in LaTeX TikZ, SVG, and Mermaid with height-aware spacing, readable loopback labels, complete container bounds, and slide decks with native inline OMML equations and source-backed visual decisions.
* **Key Invariant**: Preserve the source's algorithm stages. Use readable orthogonal routing, explicit line breaks for multiline math, and matched dimensions/aligned functional tiers only for comparable passes. Actual node heights govern clear gaps; coordinate starting points are not a completion check. Render slide equations as native editable OMML without rasterization or unicode approximations; slides may only state claims grounded in the paper.
* **Figure completion gate**: Compile/render with the format's native renderer, open the raster image, and check all five criteria: node spacing, connector/text clearance, labels clear of borders, complete container bounds and comparable-card alignment, and outer margins. Fix defects, rerender, and reopen the image before declaring completion. If rendering or image inspection is unavailable, explicitly mark the figure as unverified.
* **Figure contract**: [figure-constraints.md](../skills/rk-academic-visualize/references/figure-constraints.md) binds every figure for a paper, slide, or blog. Every block that names an object, actor, action, or state carries one icon; labels have 1 to 4 words and a block at most 10; the caption carries the rest without dropping a stage or branch. Text, icon size, and word budget are checked at the final width with `check-svg-layout.py figure.svg --profile paper|paper-wide|slide|blog` (`--chart` for data charts, `--final-width` for a venue width). The six pinned icon libraries need no visible credit; the ledger or source comment keeps the license notice.
* **Slide visual and asset gate**: Each new content/recap slide records `visual.type`, `purpose` and `source`, or `type: "none"` with a reason. Prefer source-generated charts and editable diagrams; a justified text-only slide is valid. For a selected external icon or illustration, check the individual license terms, then record URL, creator, license, version/access date, changes, usage and SHA-256 in `visual-ledger.json`. Run `python3 skills/rk-academic-visualize/scripts/check-visual-plan.py slide-plan.json [visual-ledger.json] --require-visual --require-pictogram` as an optional second lint after the deck checker. For icons, `scripts/icon-url.py` prints release-pinned URLs from six open libraries (offline), the agent fetches the file itself and falls back to the next mirror or library, and `scripts/register-icon.py register` sanitizes, harmonizes stroke/size/color, renders a PNG, and writes the ledger entry; `register-icon.py sheet` lays mixed icons side by side for QA. Insert PNG into the PPTX, then inspect the exported PDF. Python 3.9+ runs the standard-library checks; the SVG renderer is required only when that asset is used. See the [visual asset guide](../skills/rk-academic-visualize/references/visual-assets.md).
* **Spacing and arrows**: Gaps between connected blocks are sized for the arrowhead, a visible stem, and any label (style guide §1.1). `check-deck.py` fails facing blocks closer than 1.2% of slide height and arrows shorter than 4% (one head) or 6% (two heads); `scripts/check-svg-layout.py figure.svg` applies the same idea to SVG figures and also reports estimated text overflow, buried arrow tips, wires across labels, and, with a profile, blocks without an icon and text too small to read.
* **Layout & rendering reference**: [Illustration guide](../skills/rk-academic-visualize/references/illustration-guide.md) owns spacing thresholds, sloped/staggered loopback labels, central/outer corridors, white label badges that preserve clear arrow continuity, and global termination placement. Start from the [illustrative two-pass TikZ source](../skills/rk-academic-visualize/assets/two-pass-flow.tex) and adapt its stages to the actual algorithm.
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-academic-visualize to draw a two-pass TikZ workflow from [source]. Preserve the algorithm stages, space nodes by actual heights, route and label loopbacks clearly, then compile, render, open the image, and fix all five visual checks before delivery."`
  - **VI**: `"Dùng @rk-academic-visualize vẽ luồng hai pass bằng TikZ từ [nguồn]. Giữ đúng các bước thuật toán, tính khoảng cách theo chiều cao thực của khối, bố trí dây và nhãn loopback dễ đọc, rồi biên dịch, render, mở ảnh và sửa đủ năm tiêu chí trước khi bàn giao."`

---

#### 11. rk-explain: Paper Explainer Page
* **Location**: [`skills/rk-explain/SKILL.md`](../skills/rk-explain/SKILL.md)
* **Domain**: Reading companions and research communication
* **Scope & Duty**: Explain one paper as a single HTML page: summary, problem, prerequisites, method, each formula with a worked example, results with their uncertainty, limits, exercises, and glossary. Figures come from `rk-academic-visualize` in its `blog` profile.
* **When NOT to Use**: Manuscript prose (`rk-write`), a progress report or talk (`rk-report`), or a comparison of many papers (`rk-survey`).
* **Page features**: One offline file with inline figures and MathML formulas, light and dark themes, a print layout, and a contents list that opens from a fixed button in the corner and marks the current section.
* **Key Invariant**: Every number, formula, and claim is traced in `assets/explain-record.md` before it reaches the page. Background knowledge and invented teaching examples are labeled. An unpublished paper stays local.
* **Build and check**:
  ```bash
  python3 skills/rk-explain/scripts/build-page.py explainer/content.html --lang vi --script explainer/labs.js --out explainer/paper.html
  python3 skills/rk-explain/scripts/check-page.py explainer/paper.html
  ```
  Then open the page at desktop and phone width, in both themes. Start from the [example fragment](../skills/rk-explain/assets/example/content.html).
* **Sample Trigger Prompts**:
  - **EN**: `"Use @rk-explain to build an HTML explainer of [paper.pdf] for graduate students outside the field, with worked examples and icon-led figures."`
  - **VI**: `"Dùng @rk-explain làm trang HTML giải thích bài báo [paper.pdf] cho người ngoài ngành, có ví dụ tính tay và hình có icon."`

---

## 4. End-to-End Scientific Playbook (From Idea to Publication)

Here is how a researcher moves through an entire scientific paper lifecycle with Research Kit:

```text
Week 1: Literature Foundation
└── @rk-survey
    ├── Inputs: Research topic & keywords
    ├── Action: Screens sources, checks retractions, maps prior art
    └── Gate Passed: assets/search-record.md filled with verified DOIs

Week 2: Idea Stress-Testing
└── @rk-idea
    ├── Inputs: Evidence map & gaps from survey
    ├── Action: Formulates primary question, drafts rival matrix
    └── Gate Passed: assets/rival-matrix.md signed off with falsification criteria

Week 3: Protocol Freeze
└── @rk-method
    ├── Inputs: Validated hypothesis
    ├── Action: Defines sample size, power analysis, metrics, baseline controls
    └── Gate Passed: assets/method-plan.md FROZEN before compute execution

Week 4: Execution & Rerun
└── @rk-ai / @rk-quantum + @rk-data
    ├── Action: Model training / simulation executed
    ├── Verification: Independent fresh rerun check directly from raw logs
    └── Gate Passed: assets/analysis-record.md generated with clean rerun logs

Week 5: Manuscript Drafting
└── @rk-write
    ├── Inputs: Verified analysis records + frozen method plan
    ├── Action: Drafts sections (1 idea/paragraph)
    └── Gate Passed: 100% claim-to-evidence audit in assets/claim-evidence-record.md

Week 6: Presentation & Dissemination
└── @rk-academic-visualize + @rk-report
    ├── Action: Generates TikZ architecture figures and defense slide decks
    └── Gate Passed: Figures rendered and visually checked; slides grounded in audited results
└── @rk-explain (optional)
    └── Action: Builds an HTML explainer page for readers of the finished paper
```

---

## 5. Quick Decision Matrix & Prompt Cheatsheet

| If you are trying to... | Call this Skill | Sample Trigger Command |
| :--- | :--- | :--- |
| Check if a paper exists or is retracted | `rk-survey` | `"@rk-survey audit citation pedigree for [DOI/Title]"` |
| Map literature on a scientific topic | `rk-survey` | `"@rk-survey map evidence and boundaries for [Topic]"` |
| Frame research questions & test against rivals | `rk-idea` | `"@rk-idea evaluate hypothesis and build rival matrix for [Problem]"` |
| Design an experiment & prevent p-hacking | `rk-method` | `"@rk-method design benchmark protocol and freeze method for [Model]"` |
| Inspect raw data & run significance tests | `rk-data` | `"@rk-data test significance and run clean rerun on [data/path]"` |
| Draft a paper section (Intro, Results, etc.) | `rk-write` | `"@rk-write draft Section 3 with 1 core idea per paragraph"` |
| Respond to critical peer reviewers | `rk-write` | `"@rk-write draft point-by-point rebuttal to Reviewer 2 comment [text]"` |
| Create a lab meeting progress update | `rk-report` | `"@rk-report generate executive progress debrief from [paper-path]"` |
| Simulate a quantum circuit or VQE locally | `rk-quantum` | `"@rk-quantum run local statevector simulation of [Hamiltonian]"` |
| Simulate repeater routing & fidelity | `rk-quantum-network` | `"@rk-quantum-network evaluate entanglement distribution fidelity"` |
| Audit ML data splits for data leakage | `rk-ai` | `"@rk-ai audit dataset preprocessing for train/test leakage"` |
| Draw a two-pass TikZ workflow | `rk-academic-visualize` | `"@rk-academic-visualize draw a two-pass flow from [source], preserve its stages, use actual node heights, render and open the image, then fix all five visual checks"` |
| Explain a paper on one HTML page | `rk-explain` | `"@rk-explain build an HTML explainer of [paper.pdf] with worked examples and icon-led figures"` |

---

## 6. Anti-Patterns & Critical Safeguards

### Anti-Pattern 1: Hallucinated Citations
* **Problem**: AI models generate plausible-sounding author names and journal titles that do not exist.
* **Research Kit Safeguard**: `rk-survey` enforces a mandatory DOI and venue check. A reference is never cited unless its identifier successfully resolves to verified text.

### Anti-Pattern 2: Post-Hoc P-Hacking & HARKing
* **Problem**: Hypothesizing After Results are Known (HARKing) and modifying metrics until p < 0.05.
* **Research Kit Safeguard**: `rk-method` requires a **Protocol Freeze** (`method-plan.md`) signed off *before* data analysis scripts are executed.

### Anti-Pattern 3: Context Window Exhaustion
* **Problem**: Massive 160+ skill catalogs occupy >14,000 standing tokens (over 7% of context) before reading your first file.
* **Research Kit Safeguard**: Research Kit limits standing metadata to <1,000 tokens (<0.50% footprint), reserving >99.5% of model context for papers, raw data, and code.

### Anti-Pattern 4: Multi-Paper Cross-Contamination
* **Problem**: AI agent working on Paper A accidentally reuses exploratory, uncommitted metrics from Paper B in the same git repository.
* **Research Kit Safeguard**: Strict Active Paper Resolution via `AGENTS.md` keeps evidence boundaries between `papers/<paper-id>/` workspaces in the same repo.
