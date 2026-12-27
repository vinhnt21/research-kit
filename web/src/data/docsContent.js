export const docsContent = {
  en: {
    hero: {
      eyebrow: "TECHNICAL HANDBOOK & REFERENCE",
      title: "Research Kit Documentation",
      subtitle: "The comprehensive guide to installing, updating, managing multiple papers in one repo, and running empirical research with the 11 procedural skills across AI agents (Cursor, Claude Code, Codex, Antigravity). Source Markdown lives in documents/.",
      stats: [
        { label: "Pipeline", value: "6 Core Stages" },
        { label: "Extensions", value: "5 Modules" },
        { label: "Standing Context", value: "<0.50%" },
        { label: "Toolchain Architecture", value: "Auditable SOPs & CLI" },
      ],
    },
    nav: {
      lifecycle: "Installation & Lifecycle",
      architecture: "Multiple Papers / One Repo",
      coreSkills: "Core Pipeline Skills (6)",
      domainSkills: "Extension Modules (5)",
      playbook: "End-to-End Playbook",
      cheatsheet: "Decision Matrix & Prompts",
      antipatterns: "Anti-Patterns & Pitfalls",
    },
    lifecycle: {
      title: "Lifecycle Management: Install, Update & Remove",
      desc: "Research Kit skills are portable Markdown SOPs. Core SOPs need only a compatible agent; suite, deck and optional visual-plan checks use Python standard-library CLI tools, slide math injection uses Pandoc, and figure verification uses native renderers plus image inspection. Selected external SVG assets need sanitization and an installed renderer for PNG output. Skill assets and utilities are covered by SHA-256 integrity checks.",
      scopesTitle: "Agent Directory & Scope Overview",
      scopesDesc: "Research Kit skills operate at two levels: Project Workspace (scoped to active project) or Machine Global (available across all sessions). The matrix below summarizes standard directory paths and update mechanisms across supported AI coding agents:",
      scopesHeaders: ["Agent Environment", "Project Scope (Workspace)", "Machine Scope (Global)", "Update Mechanism"],
      scopes: [
        {
          agent: "Google Antigravity / Gemini",
          workspace: ".agents/skills/",
          global: "~/.gemini/config/skills/",
          update: "Workspace: npx skills update | Global: sync from local repository (cp -r skills/rk-* ~/.gemini/config/skills/)",
        },
        {
          agent: "Cursor",
          workspace: ".cursor/skills/",
          global: "~/.cursor/skills/",
          update: "npx skills update or gh skill update",
        },
        {
          agent: "Claude Code",
          workspace: ".claude/skills/",
          global: "~/.claude/skills/",
          update: "npx skills update or gh skill update",
        },
        {
          agent: "OpenAI Codex",
          workspace: ".codex/skills/",
          global: "~/.codex/skills/",
          update: "npx skills update or gh skill update",
        },
      ],
      methods: [
        {
          id: "skills-cli",
          name: "Skills CLI (Recommended by Vercel Labs)",
          desc: "The standard agent skills manager with full CRUD support across popular coding agents.",
          note: "Scope Note: npx skills installs and updates within .agents/skills/ in the active project directory (Workspace scope), which Antigravity automatically discovers. For Machine-Global installation across all Antigravity workspaces, use the local repository sync method or GitHub CLI (see the Local / Git Clone tab).",
          installCmd: "npx skills add vinhnt21/research-kit\n# Install a single skill only:\nnpx skills add vinhnt21/research-kit --skill rk-ai",
          updateCmd: "npx skills update            # Check & update all\nnpx skills update -y         # Unattended (CI/auto)\nnpx skills update rk-survey  # Update single skill\n\n# Note: This updates .agents/skills/. For Antigravity global scope (~/.gemini/config/skills/), see the 'Local / Git Clone' tab.",
          removeCmd: "npx skills remove            # Interactive selection\nnpx skills remove rk-ai -y   # Remove single skill",
        },
        {
          id: "github-cli",
          name: "GitHub CLI (v2.90.0+)",
          desc: "Install directly into specific agent profiles via native GitHub CLI commands.",
          installCmd: "gh skill install vinhnt21/research-kit --agent cursor\n# Options: --agent claude-code | --agent codex | --agent antigravity\n# Antigravity IDE Global Scope:\ngh skill install vinhnt21/research-kit --dir ~/.gemini/config/skills --all",
          updateCmd: "gh skill update --dry-run    # Preview changes\ngh skill update --all        # Update all skills\ngh skill update rk-data      # Update single skill\n# Update Antigravity global:\ngh skill update --dir ~/.gemini/config/skills --all",
          removeCmd: "# Note: gh skill currently lacks native remove (Issue #13706)\ngh skill list --json name,path  # 1. Locate install path\nrm -rf <path_to_skill>          # 2. Delete skill directory",
        },
        {
          id: "agent-assisted",
          name: "Agent-Assisted Installation (ZIP)",
          desc: "Download ZIP and let your AI agent extract and copy skills automatically.",
          installCmd: "# 1. Download: https://github.com/vinhnt21/research-kit/archive/refs/heads/main.zip\n# 2. Prompt your agent:\nExtract research-kit-main.zip and copy folders from skills/rk-* into your skills directory (~/.gemini/config/skills/ for Antigravity, ~/.cursor/skills/, ~/.claude/skills/, or ~/.codex/skills/).",
          updateCmd: "Re-download the ZIP and prompt the agent to overwrite the destination skills directory (e.g. ~/.gemini/config/skills/ for Antigravity).",
          removeCmd: "Prompt your agent: Delete all rk-* folders from your skills directory.",
        },
        {
          id: "manual",
          name: "Local Repository / Git Clone Setup",
          desc: "Use your local repository clone directly or clone from GitHub for instantaneous zero-latency setup and updates.",
          note: "Local directory tip: If you already have the research-kit repository on your local machine, run the sync commands directly from your local repository root without cloning again.",
          installCmd: "# Step 1: Open your local research-kit repository (or clone):\n# git clone https://github.com/vinhnt21/research-kit.git\ncd /path/to/research-kit\n\n# Step 2: Copy to target agent directory:\n# --- Google Antigravity / Gemini ---\ncp -r skills/rk-* ~/.gemini/config/skills/  # Machine-Global IDE scope\n# cp -r skills/rk-* .agents/skills/           # Project Workspace scope\n\n# --- Other Agents ---\n# cp -r skills/rk-* ~/.cursor/skills/         # Cursor (Global)\n# cp -r skills/rk-* ~/.claude/skills/         # Claude Code (Global)\n# cp -r skills/rk-* ~/.codex/skills/          # OpenAI Codex (Global)",
          updateCmd: "# Step 1: Pull latest changes in your local research-kit directory:\ncd /path/to/research-kit && git pull\n\n# Step 2: Overwrite destination agent directory:\n# --- Update Antigravity / Gemini Global ---\ncp -r skills/rk-* ~/.gemini/config/skills/\n# Or use rsync for clean sync (prunes removed files):\n# for s in skills/rk-*; do rsync -a --delete \"$s/\" \"$HOME/.gemini/config/skills/$(basename $s)/\"; done\n\n# --- Update Antigravity Project Workspace ---\n# cp -r skills/rk-* .agents/skills/\n\n# --- Update other agents ---\n# cp -r skills/rk-* ~/.cursor/skills/         # Cursor\n# cp -r skills/rk-* ~/.claude/skills/         # Claude Code\n# cp -r skills/rk-* ~/.codex/skills/          # OpenAI Codex",
          removeCmd: "# Remove from Antigravity Global:\nrm -rf ~/.gemini/config/skills/rk-*\n# Remove from Project Workspace: rm -rf .agents/skills/rk-*\n# Remove from Cursor: rm -rf ~/.cursor/skills/rk-*",
        },
      ],
      prerequisitesTitle: "Environment & Toolchain Prerequisites",
      prerequisitesDesc: "Core SOPs require only a compatible Markdown-capable agent. Use Python for suite/deck and optional visual-plan checks, Pandoc for slide math injection, and an installed native renderer plus a raster image viewer for verified figures or selected SVG assets:",
      prerequisitesHeaders: ["Tool / Runtime", "Version", "Role in Pipeline", "Requirement & Footprint"],
      prerequisites: [
        {
          tool: "Python",
          version: "3.9+",
          role: "Test suites, OOXML inspection, optional visual-plan linting, SVG sanitization, suite hash verification",
          status: "Required for suite and deck checks",
          note: "Standard library only (xml.etree, zipfile, hashlib, unittest); zero pip dependencies",
        },
        {
          tool: "Pandoc",
          version: "3.0+",
          role: "Compiles LaTeX formulas into native PowerPoint OMML (a14:m)",
          status: "Required for slide math injection",
          note: "Standalone CLI tool, invoked deterministically",
        },
        {
          tool: "LaTeX / TikZ",
          version: "TeX Live 2022+ / MacTeX",
          role: "Compiles .tex TikZ source to vector PDF",
          status: "Required for local TikZ rendering",
          note: "Optional for core Markdown SOPs",
        },
        {
          tool: "Figure renderer & image viewer",
          version: "Format-dependent",
          role: "Rasterize PDF, render Mermaid/SVG, and open raster images for visual inspection",
          status: "Required for verified figures",
          note: "Use installed tools such as Ghostscript/Poppler, a Mermaid renderer, or a browser/vector renderer; optional for core SOPs",
        },
        {
          tool: "Git",
          version: "2.30+",
          role: "Workspace and revision control",
          status: "Required",
          note: "Standard version control",
        },
        {
          tool: "PowerPoint / Office",
          version: "2010+",
          role: "Viewing and natively editing rendered OMML equations",
          status: "Optional",
          note: "Equations remain native DrawingML/XML and fully editable",
        },
      ],
      verificationCmdsTitle: "Environment Verification Commands",
      verificationCmds: [
        {
          label: "Verify Python & Cryptographic Suite Check",
          cmd: "python3 scripts/check-suite.py",
        },
        {
          label: "Verify Pandoc Availability for Math Injection",
          cmd: "pandoc --version",
        },
        {
          label: "Run Figure, Prose, and Explainer Unit Tests",
          cmd: "python3 -m unittest discover skills/rk-academic-visualize/scripts/tests\npython3 -m unittest discover skills/rk-write/scripts/tests\npython3 -m unittest discover skills/rk-explain/scripts/tests",
        },
        {
          label: "Check Visual Decisions and External Asset Provenance",
          cmd: "python3 skills/rk-academic-visualize/scripts/check-visual-plan.py slide-plan.json --require-visual --require-pictogram\n# If external assets are used, insert visual-ledger.json before --require-visual.",
        },
        {
          label: "Find Pinned Icon URLs Across Six Open Libraries (Offline)",
          cmd: "python3 skills/rk-academic-visualize/scripts/icon-url.py --concept dataset --language line\n# Fetch one URL yourself; on failure try the next mirror, then the next library.",
        },
        {
          label: "Register, Harmonize, and Render a Downloaded Icon",
          cmd: "python3 skills/rk-academic-visualize/scripts/register-icon.py register downloads/database.svg --library tabler --name database --out-dir assets --ledger visual-ledger.json --slides 4",
        },
        {
          label: "Check an SVG Figure: Icons, Wording, Size, and Spacing",
          cmd: "python3 skills/rk-academic-visualize/scripts/check-svg-layout.py figure.svg --profile paper\n# Profiles: paper, paper-wide, slide, blog. Add --chart for a data chart.",
        },
        {
          label: "Check a Draft for Questions and Filler",
          cmd: "python3 skills/rk-write/scripts/check-prose.py manuscript/draft.md",
        },
        {
          label: "Build and Check a Paper Explainer Page",
          cmd: "python3 skills/rk-explain/scripts/build-page.py explainer/content.html --lang vi --script explainer/labs.js --out explainer/paper.html\npython3 skills/rk-explain/scripts/check-page.py explainer/paper.html",
        },
        {
          label: "Sanitize a Selected SVG Before PNG Rendering",
          cmd: "python3 skills/rk-academic-visualize/scripts/sanitize-svg.py assets/raw/icon.svg assets/sanitized/icon.svg\n# Render the sanitized SVG to PNG with an installed renderer, then inspect the deck PDF.",
        },
        {
          label: "Discover Figure Renderers & PDF Rasterizers",
          cmd: "command -v pdflatex\ncommand -v xelatex\ncommand -v gs\ncommand -v pdftoppm\n# Use the installed tools appropriate to your figure format.",
        },
        {
          label: "Render the TikZ Example, Then Open the PNG for Visual QA",
          cmd: "mkdir -p figure-output\npdflatex -interaction=nonstopmode -halt-on-error -output-directory=figure-output skills/rk-academic-visualize/assets/two-pass-flow.tex\ngs -dSAFER -dNOPAUSE -dBATCH -sDEVICE=pngalpha -r300 -sOutputFile=figure-output/two-pass-flow.png figure-output/two-pass-flow.pdf\n# Open figure-output/two-pass-flow.png with the agent's image viewer; check all five visual criteria.",
        },
        {
          label: "Render Mermaid with an Installed Native Renderer",
          cmd: "mmdc -i figure.mmd -o figure.png\n# Open figure.png and inspect it. For SVG, export a raster image with a browser/vector renderer, then open it.\n# If rendering or image inspection is unavailable, report the figure as unverified.",
        },
      ],
      healthCheckTitle: "Integrity Verification (Health Check)",
      healthCheckDesc: "Run the deterministic test suite to verify frontmatter limits, relative links, and reference files:",
      healthCheckCmd: "python3 scripts/check-suite.py",
      cacheWarning: "Important: Agents index skills into memory at session startup. Always restart your agent or start a new chat session after updating or removing skills.",
    },
    architecture: {
      title: "Multiple Papers in One Repo & Evidence Boundaries",
      desc: "Scientific research frequently keeps multiple drafts, sibling experiments, or exploratory ideas in the same lab repository. Without strict boundaries, AI agents trigger cross-contamination.",
      principles: [
        {
          title: "Active Paper Resolution Rule",
          desc: "The agent must declare the active paper from the prompt, current working directory, or local AGENTS.md before reading files or running experiments. If ambiguous, the agent must ask.",
        },
        {
          title: "Strict Evidence Boundary",
          desc: "Sibling drafts, uncommitted test scripts, or unpublished results in sister folders are NEVER valid evidence, baseline data, or citations for the active paper.",
        },
        {
          title: "Audited Read-Only Literature Shelf",
          desc: "Centralized literature/ folder is shared for universal reference in read-only mode. Every cited paper must be audited independently for the active manuscript.",
        },
      ],
      tree: `my-research-lab/                # Root Laboratory Repository
├── AGENTS.md                   # Global lab standards & coding rules
├── literature/                 # Shared literature (AUDITED READ-ONLY)
│   ├── references.bib          # Universal BibTeX citation registry
│   └── pdfs/                   # Downloaded source preprints and PDFs
│
├── papers/                     # Independent, Partitioned Paper Workspaces
│   ├── 2026-vqe-optimization/  # [Active Paper 1]
│   │   ├── AGENTS.md           # Active Paper Declaration (Scope, Questions, Hypotheses)
│   │   ├── src/                # Experimental code for Paper 1
│   │   ├── data/               # Dedicated raw data & independent rerun logs
│   │   ├── figures/            # Publication figures for Paper 1
│   │   └── manuscript/         # LaTeX / Markdown manuscript sources
│   │
│   └── 2026-routing-protocol/  # [Active Paper 2] - Separate workspace in same repo
│       ├── AGENTS.md           # Active Paper Declaration for Paper 2
│       ├── src/
│       ├── data/
│       ├── figures/
│       └── manuscript/
│
└── shared/                     # (Optional) Verified common math/plot utilities`,
    },
    coreSkills: {
      title: "Core Pipeline Skills (6 Stages)",
      desc: "The 6 procedural skills covering the complete scientific paper lifecycle from initial literature mapping to publication and dissemination:",
      items: [
        {
          id: "rk-survey",
          stage: "Stage 01",
          name: "Literature Survey & Provenance",
          duty: "Set a clear search scope, verify that citations exist, check for retractions, and summarize prior evidence by topic.",
          whenToUse: "Surveying prior work, verifying if citations actually exist, mapping claims across papers.",
          whenNotToUse: "Idea ranking, experimental protocol design, writing paper prose.",
          inputs: "Research keywords, problem statement, literature/references.bib.",
          outputs: "assets/search-record.md, assets/citation-checklist.md, Evidence Map.",
          gate: "Search scope is locked with clear stop rules. Key citations have real DOIs or venues. No invented references.",
          promptVi: "Gọi @rk-survey để khảo sát tài liệu về quantum repeater. Kiểm tra nguồn gốc và lập checklist trích dẫn cho 5 bài báo nền tảng.",
          promptEn: "Run @rk-survey to map recent literature on quantum repeaters. Complete a citation check on the top 5 baseline papers.",
          files: "references/search-boundary.md, citation-check.md, evidence-map.md",
        },
        {
          id: "rk-idea",
          stage: "Stage 02",
          name: "Hypothesis & Rival Falsification",
          duty: "Form the research question, compare it with rival explanations, state what would falsify it, and check for bias.",
          whenToUse: "Turning a raw intuition into a falsifiable hypothesis, stress-testing against rival explanations.",
          whenNotToUse: "Searching literature, writing simulation code or benchmark scripts.",
          inputs: "Evidence map and research gaps from rk-survey.",
          outputs: "assets/hypothesis-record.md, assets/rival-matrix.md, go / stop decision log.",
          gate: "Falsification criteria are written before coding. The researcher must approve the go / stop decision.",
          promptVi: "Dùng @rk-idea để phản biện giả thuyết về thuật toán cắt tỉa mạng nơ-ron, lập bảng giả thuyết cạnh tranh và chỉ rõ điều kiện bác bỏ.",
          promptEn: "Use @rk-idea to stress-test our hypothesis regarding neural network pruning against 3 rival explanations.",
          files: "references/framing.md, hypothesis-quality.md, rivals-and-falsification.md",
        },
        {
          id: "rk-method",
          stage: "Stage 03",
          name: "Methodology & Protocol Freeze",
          duty: "Design the experiment, choose baselines, estimate needed sample size, budget compute, and freeze the protocol.",
          whenToUse: "Designing experimental protocols, determining sample size, freezing analysis plan to prevent p-hacking.",
          whenNotToUse: "Analyzing experimental output data, drafting manuscript prose.",
          inputs: "Accepted hypothesis from rk-idea.",
          outputs: "assets/method-plan.md (frozen experimental protocol).",
          gate: "Protocol freeze: variables, metrics, statistical tests, and stop rules are locked before any analysis script runs.",
          promptVi: "Gọi @rk-method để thiết kế thí nghiệm benchmark so sánh, ước tính cỡ mẫu cần thiết và đóng băng file method-plan.md.",
          promptEn: "Apply @rk-method to design the benchmark protocol for our routing algorithm. Calculate sample size and freeze protocol.",
          files: "references/design-choice.md, power-and-precision.md, feasibility-and-freeze.md",
        },
        {
          id: "rk-data",
          stage: "Stage 04",
          name: "Raw Data & Rerun Verification",
          duty: "Inspect raw data, run statistical tests, make publication figures, flag anomalies, and rerun from raw inputs.",
          whenToUse: "Inspecting raw CSV/JSON logs, running t-tests/ANOVA/CI, reproducing figures directly from raw inputs.",
          whenNotToUse: "Altering the frozen protocol, drafting manuscript conclusions without reruns.",
          inputs: "Frozen method plan (method-plan.md) and raw data in data/.",
          outputs: "assets/analysis-record.md, clean rerun execution log, publication figures.",
          gate: "A clean rerun from raw data is required. No number or figure is accepted without that rerun.",
          promptVi: "Dùng @rk-data kiểm tra phân phối dữ liệu thô tại data/run-01/, chạy kiểm định thống kê và chạy lại độc lập từ dữ liệu gốc.",
          promptEn: "Run @rk-data to inspect raw data in data/run-01/, test for statistical significance, and verify clean rerun reproducibility.",
          files: "references/inspect.md, test-choice.md, figures.md, anomalies-and-rerun.md",
        },
        {
          id: "rk-write",
          stage: "Stage 05",
          name: "Structured Manuscript Drafting",
          duty: "Draft the paper in direct declarative prose with one idea per paragraph, check every claim against evidence, and write reviewer replies.",
          whenToUse: "Drafting Abstract, Intro, Methods, Results, Discussion; auditing claim-to-evidence parity; peer-review rebuttal.",
          whenNotToUse: "Recalculating statistics from raw data, building slide decks.",
          inputs: "assets/analysis-record.md, assets/method-plan.md, assets/search-record.md.",
          outputs: "manuscript/*.tex or *.md, assets/claim-evidence-record.md, formal author rebuttal.",
          gate: "Every claim and number must point back to a verified rerun log or a checked citation.",
          promptVi: "Gọi @rk-write để viết phần Kết quả (Section 4). Đảm bảo mỗi đoạn 1 ý chính và đối chiếu số liệu với analysis-record.md.",
          promptEn: "Use @rk-write to draft Section 4 (Results). Ensure each paragraph has 1 core idea and audit claims against analysis-record.md.",
          files: "references/claim-evidence.md, section-roles.md, paragraph-flow.md, review-and-response.md, writing-style.md, scripts/check-prose.py",
        },
        {
          id: "rk-report",
          stage: "Stage 06",
          name: "Dissemination & Reporting",
          duty: "Write lab progress notes, short briefs for advisors or funders, and outlines for defense or talks.",
          whenToUse: "Weekly lab updates, milestone reports for grant directors, thesis defense outlines.",
          whenNotToUse: "Rendering TikZ diagrams, making unverified marketing claims.",
          inputs: "Completed manuscript draft, analysis record, or milestone outcomes.",
          outputs: "assets/report-record.md, executive briefing document.",
          gate: "Reports may only include empirically checked results. Speculation must be labeled as speculation.",
          promptVi: "Dùng @rk-report lập báo cáo tóm tắt 2 trang cho buổi họp lab tuần này, tập trung vào kết quả thực nghiệm đã kiểm chứng.",
          promptEn: "Use @rk-report to prepare a 2-page progress debrief for our weekly lab meeting covering validated results only.",
          files: "references/report-gate.md",
        },
      ],
    },
    domainSkills: {
      title: "Specialist Extensions (5 Modules)",
      desc: "Domain-specific extensions reflecting specialized computational disciplines and scientific visualization:",
      items: [
        {
          id: "rk-quantum",
          domain: "Quantum Computing",
          duty: "Hamiltonian models, local circuit simulation, variational algorithms (VQE, QAOA), and quantum state tomography.",
          invariant: "Default to local simulation. Running on real cloud QPU hardware needs an explicit cost approval first.",
          promptVi: "Dùng @rk-quantum mô phỏng mạch VQE cho phân tử H2 bằng Qiskit chạy cục bộ trên máy.",
          promptEn: "Use @rk-quantum to build a local statevector simulation of a 12-qubit Heisenberg Hamiltonian using Qiskit.",
          files: "references/model-checks.md, execution-boundary.md, assets/quantum-run-record.md",
        },
        {
          id: "rk-quantum-network",
          domain: "Quantum Networks",
          duty: "Entanglement distribution, quantum memory repeaters, routing and scheduling, and Bell-state fidelity checks.",
          invariant: "Check fidelity limits and protocol state before claiming any routing throughput.",
          promptVi: "Gọi @rk-quantum-network mô phỏng trao đổi liên đới qua chuỗi 4 trạm lặp và tính độ trung thực bị suy giảm.",
          promptEn: "Use @rk-quantum-network to simulate entanglement swapping across a 5-node linear repeater chain and compute fidelity.",
          files: "Self-contained protocol specification (SKILL.md)",
        },
        {
          id: "rk-ai",
          domain: "AI & Machine Learning",
          duty: "Keep train/val/test splits strict, catch data leakage, set reproducible seeds, and compare fairly to baselines.",
          invariant: "No data leakage: scaling, imputation, and other fits may use the train split only.",
          promptVi: "Dùng @rk-ai kiểm tra quy trình tiền xử lý để không bị rò rỉ dữ liệu giữa tập train/test và kiểm tra seed cố định.",
          promptEn: "Run @rk-ai to audit our data preprocessing pipeline for temporal leakage and verify fixed seed reproducibility.",
          files: "references/leakage-and-splits.md, evaluation.md, assets/ml-eval-record.md",
        },
        {
          id: "rk-academic-visualize",
          domain: "Scientific Visualization & Slides",
          examples: "View the TikZ figure and native-equation slide in the development log; click an image to enlarge it",
          duty: "Icon-led TikZ, Mermaid, and SVG figures for papers, slides, and blogs, with limits on words, icons, and size; source-grounded talk slides with native inline OMML math, explicit visual decisions, and per-asset provenance.",
          invariant: "Preserve source algorithm stages and five figure checks. For each new content slide, choose a source-backed chart, icon-led diagram, selected licensed asset, or justified text-only layout. Size gaps for arrows, not just to avoid overlap. Sanitize external SVG before PNG rendering. The pinned icon libraries need no visible credit. Unavailable rendering or image inspection means unverified.",
          promptVi: "Dùng @rk-academic-visualize vẽ luồng hai pass bằng TikZ từ [nguồn]. Giữ đúng các bước, tính khoảng cách theo chiều cao thực, bố trí dây và nhãn loopback dễ đọc, rồi render, mở ảnh và sửa đủ năm tiêu chí trực quan.",
          promptEn: "Use @rk-academic-visualize to draw a two-pass TikZ flow from [source]. Preserve its stages, use actual node heights, route and label loopbacks clearly, then render, open the image, and fix all five visual checks.",
          files: "references/figure-constraints.md, references/illustration-guide.md, references/style-guide.md, references/visual-assets.md, references/icon-sources.json, scripts/inject-math.py, scripts/inject-morph.py, scripts/check-deck.py, scripts/check-visual-plan.py, scripts/check-svg-layout.py, scripts/icon-url.py, scripts/register-icon.py, scripts/sanitize-svg.py",
        },
        {
          id: "rk-explain",
          domain: "Paper Explainer Page",
          duty: "Explain one paper as a single offline HTML page: method, formulas with worked examples, labs, results, limits, and exercises. A fixed corner button opens the contents list.",
          invariant: "Every number, formula, and claim is traced to the paper before it reaches the page. Invented teaching examples are labeled. An unpublished paper stays local.",
          promptVi: "Dùng @rk-explain làm trang HTML giải thích bài báo [paper.pdf] cho người ngoài ngành, có ví dụ tính tay và hình có icon.",
          promptEn: "Use @rk-explain to build an HTML explainer of [paper.pdf] for graduate students outside the field, with worked examples and icon-led figures.",
          files: "references/page-structure.md, references/explanation-style.md, assets/explainer-template.html, assets/explain-record.md, assets/example/, scripts/build-page.py, scripts/check-page.py",
        },
      ],
    },
    playbook: {
      title: "End-to-End Scientific Playbook",
      desc: "How a research team moves through the 6 stages in order, with a clear file handoff at each step:",
      steps: [
        {
          phase: "Week 1",
          skill: "rk-survey",
          title: "Literature Grounding & Provenance",
          desc: "Screen papers, audit citations against retraction databases, lock search boundary, and produce assets/search-record.md.",
        },
        {
          phase: "Week 2",
          skill: "rk-idea",
          title: "Hypothesis Stress-Testing",
          desc: "Formulate core research question, construct rival hypothesis matrix, establish falsification rules, and produce assets/rival-matrix.md.",
        },
        {
          phase: "Week 3",
          skill: "rk-method",
          title: "Experimental Protocol Freeze",
          desc: "Estimate needed sample size, lock metrics and baselines, and freeze assets/method-plan.md before any run.",
        },
        {
          phase: "Week 4",
          skill: "rk-ai / rk-quantum + rk-data",
          title: "Execution & Clean Rerun Verification",
          desc: "Run models/simulations, inspect raw data, perform statistical hypothesis tests, and log fresh rerun verification in assets/analysis-record.md.",
        },
        {
          phase: "Week 5",
          skill: "rk-write",
          title: "Structured Manuscript Drafting",
          desc: "Draft sections using 1 core idea per paragraph, perform 100% claim-to-evidence audit, and produce assets/claim-evidence-record.md.",
        },
        {
          phase: "Week 6",
          skill: "rk-academic-visualize + rk-report",
          title: "Visualization & Dissemination",
          desc: "Render and visually inspect architecture figures, fix and rerender defects, build source-grounded defense slides, and produce an executive briefing in assets/report-record.md.",
        },
      ],
    },
    cheatsheet: {
      title: "Quick Decision Matrix & Prompt Cheatsheet",
      desc: "Find the exact skill and sample prompt for your current research task:",
      headers: ["Task / Objective", "Skill to Call", "Ready-to-Use Prompt Template"],
      rows: [
        {
          task: "Check if a paper is real or retracted",
          skill: "rk-survey",
          prompt: "@rk-survey audit citation pedigree for [DOI or Paper Title]",
        },
        {
          task: "Systematic literature search boundary",
          skill: "rk-survey",
          prompt: "@rk-survey map evidence and search boundaries for [Research Topic]",
        },
        {
          task: "Stress-test hypothesis against rivals",
          skill: "rk-idea",
          prompt: "@rk-idea evaluate hypothesis and build rival matrix for [Problem Statement]",
        },
        {
          task: "Design protocol & prevent p-hacking",
          skill: "rk-method",
          prompt: "@rk-method design benchmark protocol, calculate sample size, and freeze method-plan.md",
        },
        {
          task: "Statistical testing & clean rerun",
          skill: "rk-data",
          prompt: "@rk-data test statistical significance and run clean rerun from [data/raw-path]",
        },
        {
          task: "Draft manuscript section with evidence audit",
          skill: "rk-write",
          prompt: "@rk-write draft Section 4 (Results) with 1 core idea per paragraph and audit against analysis-record.md",
        },
        {
          task: "Rebuttal to peer reviewer comments",
          skill: "rk-write",
          prompt: "@rk-write draft point-by-point rebuttal to Reviewer 2 comment: [Paste comment]",
        },
        {
          task: "Weekly lab meeting progress briefing",
          skill: "rk-report",
          prompt: "@rk-report generate 2-page progress debrief from [paper-workspace]",
        },
        {
          task: "Local quantum circuit / VQE simulation",
          skill: "rk-quantum",
          prompt: "@rk-quantum run local statevector simulation of [Hamiltonian] with Qiskit",
        },
        {
          task: "Quantum network repeater routing",
          skill: "rk-quantum-network",
          prompt: "@rk-quantum-network evaluate entanglement distribution fidelity across repeater chain",
        },
        {
          task: "Audit ML pipeline for data leakage",
          skill: "rk-ai",
          prompt: "@rk-ai audit dataset preprocessing for train/test leakage and check fixed seed reproducibility",
        },
        {
          task: "Two-pass TikZ workflow with visual QA",
          skill: "rk-academic-visualize",
          prompt: "@rk-academic-visualize draw a two-pass flow from [source], preserve its stages, use actual node heights, render and open the image, then fix all five visual checks",
        },
        {
          task: "Explain a paper on one HTML page",
          skill: "rk-explain",
          prompt: "@rk-explain build an HTML explainer of [paper.pdf] with worked examples and icon-led figures",
        },
      ],
    },
    antipatterns: {
      title: "Anti-Patterns & Critical Safeguards",
      desc: "Common pitfalls when using AI for scientific research and how Research Kit prevents them:",
      items: [
        {
          name: "Citation Hallucination",
          problem: "LLMs invent plausible-sounding author names, venues, and preprints that do not exist.",
          safeguard: "rk-survey enforces mandatory DOI verification and citation pedigree check. Unverified sources cannot be cited.",
        },
        {
          name: "Post-Hoc P-Hacking & HARKing",
          problem: "Hypothesizing After Results are Known (HARKing) and modifying metrics until p < 0.05.",
          safeguard: "rk-method requires a locked Protocol Freeze (method-plan.md) before experimental data analysis begins.",
        },
        {
          name: "Context Window Bloat",
          problem: "Catalogs with 160+ skills consume >14,000 standing tokens (>7% of context), causing context exhaustion.",
          safeguard: "Research Kit caps standing footprint under 1,000 tokens (<0.50%), freeing >99.5% of context for papers and raw data.",
        },
        {
          name: "Multi-Paper Cross-Contamination",
          problem: "Agent working on Paper A accidentally imports exploratory baseline numbers from Paper B in the same repo.",
          safeguard: "Declare the active paper in AGENTS.md so each papers/<paper-id>/ workspace keeps its own evidence boundary.",
        },
      ],
    },
  },
  vi: {
    hero: {
      eyebrow: "CẨM NANG KỸ THUẬT & HƯỚNG DẪN VẬN HÀNH",
      title: "Tài Liệu Hướng Dẫn Research Kit",
      subtitle: "Cẩm nang hướng dẫn đầy đủ từ cài đặt, cập nhật, quản lý nhiều bài báo trong cùng một repo đến quy trình nghiên cứu thực nghiệm với 11 kỹ năng chuẩn hoá cho AI agent (Cursor, Claude Code, Codex, Antigravity). Nguồn Markdown nằm trong documents/.",
      stats: [
        { label: "Quy trình", value: "6 Giai đoạn lõi" },
        { label: "Mở rộng", value: "5 Module" },
        { label: "Chiếm dụng Context", value: "<0,50%" },
        { label: "Kiến trúc công cụ", value: "SOP chuẩn & CLI độc lập" },
      ],
    },
    nav: {
      lifecycle: "Cài đặt & Vòng đời",
      architecture: "Nhiều bài báo / cùng repo",
      coreSkills: "6 Kỹ Năng Cốt Lõi",
      domainSkills: "5 Module Mở Rộng",
      playbook: "Kịch Bản Thực Chiến",
      cheatsheet: "Bảng Tra Cứu & Prompt",
      antipatterns: "Cạm Bẫy & Phòng Vệ",
    },
    lifecycle: {
      title: "Quản Trị Vòng Đời: Cài Đặt, Cập Nhật & Gỡ Bỏ",
      desc: "Các skill Research Kit là SOP Markdown dùng được trên nhiều môi trường. SOP cốt lõi chỉ cần agent tương thích; kiểm tra bộ skill, deck và visual plan tùy chọn dùng CLI thư viện chuẩn Python, chèn toán vào slide dùng Pandoc, còn xác minh hình dùng renderer đúng định dạng rồi mở ảnh. SVG ngoài được làm sạch trước khi render thành PNG bằng công cụ đã cài. Tài nguyên và công cụ của skill được kiểm tra toàn vẹn bằng SHA-256.",
      scopesTitle: "Tổng Quan Phạm Vi Hoạt Động & Thư Mục Cài Đặt Theo Agent",
      scopesDesc: "Kỹ năng nghiên cứu có thể hoạt động ở 2 cấp độ: Cục bộ dự án (Workspace - chỉ dự án hiện tại nhận diện) hoặc Toàn cục máy (Global - sẵn sàng cho mọi phiên làm việc). Bảng dưới đây đối chiếu thư mục cấu hình và cơ chế cập nhật chuẩn xác cho từng AI Agent:",
      scopesHeaders: ["Môi trường Agent", "Phạm vi Dự án (Workspace)", "Phạm vi Toàn cục (Global)", "Cách cập nhật (Update)"],
      scopes: [
        {
          agent: "Google Antigravity / Gemini",
          workspace: ".agents/skills/",
          global: "~/.gemini/config/skills/",
          update: "Dự án: npx skills update | Toàn cục: chép đè từ thư mục mã nguồn local (cp -r skills/rk-* ~/.gemini/config/skills/)",
        },
        {
          agent: "Cursor",
          workspace: ".cursor/skills/",
          global: "~/.cursor/skills/",
          update: "npx skills update hoặc gh skill update",
        },
        {
          agent: "Claude Code",
          workspace: ".claude/skills/",
          global: "~/.claude/skills/",
          update: "npx skills update hoặc gh skill update",
        },
        {
          agent: "OpenAI Codex",
          workspace: ".codex/skills/",
          global: "~/.codex/skills/",
          update: "npx skills update hoặc gh skill update",
        },
      ],
      methods: [
        {
          id: "skills-cli",
          name: "Skills CLI (Khuyên dùng từ Vercel Labs)",
          desc: "Trình quản lý kỹ năng tiêu chuẩn cho các AI coding agent: cài, cập nhật, gỡ và liệt kê skill trong dự án.",
          note: "Lưu ý về phạm vi cho Antigravity: npx skills mặc định cài đặt vào .agents/skills/ bên trong thư mục dự án (Workspace scope), Antigravity sẽ tự động nhận diện cho dự án đó. Để cài đặt hoặc cập nhật Toàn cục (Global) cho Antigravity IDE (~/.gemini/config/skills/), hãy dùng lệnh sao chép từ thư mục mã nguồn local hoặc GitHub CLI (xem các tab tương ứng).",
          installCmd: "npx skills add vinhnt21/research-kit\n# Cài lẻ riêng một skill:\nnpx skills add vinhnt21/research-kit --skill rk-ai",
          updateCmd: "npx skills update            # Quét & cập nhật tất cả skill trong dự án\nnpx skills update -y         # Tự động xác nhận (CI/auto)\nnpx skills update rk-survey  # Cập nhật riêng 1 skill\n\n# Lưu ý: Lệnh này cập nhật cho dự án (.agents/skills/). Để cập nhật Toàn cục cho Antigravity (~/.gemini/config/skills/), xem tab 'Sao Chép Từ Thư Mục Local'.",
          removeCmd: "npx skills remove            # Chọn skill cần gỡ bằng menu\nnpx skills remove rk-ai -y   # Gỡ bỏ trực tiếp 1 skill",
        },
        {
          id: "github-cli",
          name: "GitHub CLI (v2.90.0+)",
          desc: "Cài đặt trực tiếp vào cấu hình của Cursor, Claude Code, Codex, hoặc Antigravity qua GitHub CLI.",
          installCmd: "gh skill install vinhnt21/research-kit --agent cursor\n# Tùy chọn: --agent claude-code | --agent codex | --agent antigravity\n# Cài đặt toàn cục cho Antigravity IDE:\ngh skill install vinhnt21/research-kit --dir ~/.gemini/config/skills --all",
          updateCmd: "gh skill update --dry-run    # Xem trước thay đổi\ngh skill update --all        # Cập nhật toàn bộ\ngh skill update rk-data      # Cập nhật riêng 1 skill\n# Cập nhật toàn cục cho Antigravity:\ngh skill update --dir ~/.gemini/config/skills --all",
          removeCmd: "# Lưu ý: gh skill chưa có lệnh remove chính thức (Issue #13706)\ngh skill list --json name,path  # 1. Xem đường dẫn cài đặt\nrm -rf <path_to_skill>          # 2. Xoá thư mục skill đó",
        },
        {
          id: "agent-assisted",
          name: "Cài Đặt Tự Động Qua Agent (File ZIP)",
          desc: "Tải file ZIP và ra lệnh cho AI agent tự động giải nén và sao chép vào đúng thư mục kỹ năng.",
          installCmd: "# 1. Tải về: https://github.com/vinhnt21/research-kit/archive/refs/heads/main.zip\n# 2. Nhập lệnh cho Agent:\nGiải nén research-kit-main.zip và chép các thư mục skills/rk-* vào thư mục kỹ năng của bạn (~/.gemini/config/skills/ cho Antigravity Toàn cục, .agents/skills/ cho Dự án, ~/.cursor/skills/, ~/.claude/skills/, hoặc ~/.codex/skills/).",
          updateCmd: "Tải lại ZIP mới nhất và yêu cầu agent chép đè vào thư mục kỹ năng tương ứng (ví dụ: ~/.gemini/config/skills/ cho Antigravity).",
          removeCmd: "Yêu cầu agent: Xoá toàn bộ các thư mục rk-* khỏi thư mục kỹ năng.",
        },
        {
          id: "manual",
          name: "Sao Chép Từ Thư Mục Mã Nguồn Local / Git Clone",
          desc: "Sử dụng trực tiếp mã nguồn trên máy local của bạn hoặc clone từ GitHub để cài đặt và cập nhật tức thì, kiểm soát tuyệt đối từng file kỹ năng.",
          note: "Mẹo cho máy local: Nếu bạn đang mở sẵn thư mục research-kit trên máy, không cần clone lại mà có thể chạy thẳng các lệnh bên dưới từ thư mục gốc của repository.",
          installCmd: "# Bước 1: Mở thư mục research-kit trên máy local của bạn (hoặc clone nếu chưa có):\n# git clone https://github.com/vinhnt21/research-kit.git\ncd /path/to/research-kit\n\n# Bước 2: Cài đặt vào thư mục của AI Agent tương ứng:\n# --- Cho Google Antigravity / Gemini ---\ncp -r skills/rk-* ~/.gemini/config/skills/  # Toàn cục máy (Global IDE)\n# cp -r skills/rk-* .agents/skills/           # Cục bộ dự án (Workspace)\n\n# --- Cho các Agent khác ---\n# cp -r skills/rk-* ~/.cursor/skills/         # Cursor (Global)\n# cp -r skills/rk-* ~/.claude/skills/         # Claude Code (Global)\n# cp -r skills/rk-* ~/.codex/skills/          # OpenAI Codex (Global)",
          updateCmd: "# Bước 1: Từ thư mục research-kit trên máy local, kéo bản mới nhất:\ncd /path/to/research-kit && git pull\n\n# Bước 2: Cập nhật đè vào thư mục kỹ năng của Agent:\n# --- Cập nhật cho Antigravity / Gemini Toàn cục ---\ncp -r skills/rk-* ~/.gemini/config/skills/\n# Hoặc dùng rsync để đồng bộ sạch (tự xóa file cũ bị bỏ):\n# for s in skills/rk-*; do rsync -a --delete \"$s/\" \"$HOME/.gemini/config/skills/$(basename $s)/\"; done\n\n# --- Cập nhật cho Antigravity Dự án (Workspace) ---\n# cp -r skills/rk-* .agents/skills/\n\n# --- Cập nhật cho các Agent khác ---\n# cp -r skills/rk-* ~/.cursor/skills/         # Cursor\n# cp -r skills/rk-* ~/.claude/skills/         # Claude Code\n# cp -r skills/rk-* ~/.codex/skills/          # OpenAI Codex",
          removeCmd: "# Gỡ bỏ khỏi Antigravity Toàn cục:\nrm -rf ~/.gemini/config/skills/rk-*\n# Gỡ bỏ khỏi Antigravity Dự án: rm -rf .agents/skills/rk-*\n# Gỡ bỏ khỏi Cursor: rm -rf ~/.cursor/skills/rk-*",
        },
      ],
      prerequisitesTitle: "Môi Trường & Công Cụ Thực Thi Cần Thiết",
      prerequisitesDesc: "SOP cốt lõi chỉ cần agent tương thích đọc được Markdown. Dùng Python để kiểm tra bộ skill/deck và visual plan tùy chọn, Pandoc để chèn toán vào slide, renderer đã cài và công cụ mở ảnh raster để xác minh hình hoặc SVG được chọn:",
      prerequisitesHeaders: ["Công cụ / Runtime", "Phiên bản", "Vai trò trong quy trình", "Mức độ yêu cầu & Dung lượng"],
      prerequisites: [
        {
          tool: "Python",
          version: "3.9+",
          role: "Chạy test suite, kiểm tra OOXML, linter visual plan tùy chọn, làm sạch SVG, xác thực mã băm",
          status: "Cần cho kiểm tra bộ skill và slide",
          note: "Chỉ dùng thư viện chuẩn (xml.etree, zipfile, hashlib, unittest); 0 thư viện ngoài (zero pip)",
        },
        {
          tool: "Pandoc",
          version: "3.0+",
          role: "Biên dịch công thức toán LaTeX sang Office Math Markup Language (OMML a14:m) native",
          status: "Cần để chèn toán vào slide",
          note: "Công cụ dòng lệnh độc lập, không daemon chạy ngầm",
        },
        {
          tool: "LaTeX / TikZ",
          version: "TeX Live 2022+ / MacTeX",
          role: "Biên dịch mã nguồn TikZ .tex sang PDF vector",
          status: "Cần khi render TikZ trên máy",
          note: "Tùy chọn với SOP Markdown cốt lõi",
        },
        {
          tool: "Công cụ render & xem ảnh",
          version: "Tùy định dạng",
          role: "Chuyển PDF thành ảnh, render Mermaid/SVG và mở ảnh raster để kiểm tra trực quan",
          status: "Cần để xác nhận hình đã kiểm tra",
          note: "Dùng công cụ đã cài như Ghostscript/Poppler, renderer Mermaid, trình duyệt/công cụ vector; tùy chọn với SOP cốt lõi",
        },
        {
          tool: "Git",
          version: "2.30+",
          role: "Quản lý workspace và theo dõi phiên bản",
          status: "Bắt buộc",
          note: "Công cụ quản lý mã nguồn tiêu chuẩn",
        },
        {
          tool: "PowerPoint / Office",
          version: "2010+",
          role: "Xem và chỉnh sửa trực tiếp công thức toán OMML trong slide",
          status: "Tùy chọn",
          note: "Công thức lưu dưới dạng XML chuẩn, sửa mượt mà trên Office/Word/PowerPoint",
        },
      ],
      verificationCmdsTitle: "Lệnh Kiểm Tra Môi Trường & Công Cụ",
      verificationCmds: [
        {
          label: "Kiểm tra Python và xác thực tính toàn vẹn mã băm",
          cmd: "python3 scripts/check-suite.py",
        },
        {
          label: "Kiểm tra sự hiện diện của Pandoc phục vụ chèn toán vào slide",
          cmd: "pandoc --version",
        },
        {
          label: "Chạy kiểm thử đơn vị cho hình, lối viết và trang giải thích",
          cmd: "python3 -m unittest discover skills/rk-academic-visualize/scripts/tests\npython3 -m unittest discover skills/rk-write/scripts/tests\npython3 -m unittest discover skills/rk-explain/scripts/tests",
        },
        {
          label: "Kiểm tra quyết định visual và nguồn gốc asset ngoài",
          cmd: "python3 skills/rk-academic-visualize/scripts/check-visual-plan.py slide-plan.json --require-visual --require-pictogram\n# Nếu dùng asset ngoài, chèn visual-ledger.json trước --require-visual.",
        },
        {
          label: "Tìm URL icon đã pin trong sáu bộ icon mở (offline)",
          cmd: "python3 skills/rk-academic-visualize/scripts/icon-url.py --concept dataset --language line\n# Tự tải một URL; nếu lỗi thử mirror kế tiếp, rồi bộ icon khác.",
        },
        {
          label: "Đăng ký, đồng bộ và render icon đã tải",
          cmd: "python3 skills/rk-academic-visualize/scripts/register-icon.py register downloads/database.svg --library tabler --name database --out-dir assets --ledger visual-ledger.json --slides 4",
        },
        {
          label: "Kiểm tra hình SVG: icon, số chữ, cỡ chữ và khoảng cách",
          cmd: "python3 skills/rk-academic-visualize/scripts/check-svg-layout.py figure.svg --profile paper\n# Profiles: paper, paper-wide, slide, blog. Add --chart for a data chart.",
        },
        {
          label: "Kiểm tra bản thảo: câu hỏi và chữ thừa",
          cmd: "python3 skills/rk-write/scripts/check-prose.py manuscript/draft.md",
        },
        {
          label: "Dựng và kiểm tra trang giải thích bài báo",
          cmd: "python3 skills/rk-explain/scripts/build-page.py explainer/content.html --lang vi --script explainer/labs.js --out explainer/paper.html\npython3 skills/rk-explain/scripts/check-page.py explainer/paper.html",
        },
        {
          label: "Làm sạch SVG đã chọn trước khi render PNG",
          cmd: "python3 skills/rk-academic-visualize/scripts/sanitize-svg.py assets/raw/icon.svg assets/sanitized/icon.svg\n# Render SVG đã làm sạch sang PNG bằng công cụ sẵn có, rồi kiểm tra PDF của deck.",
        },
        {
          label: "Tìm Renderer Hình & Công Cụ Chuyển PDF Thành Ảnh",
          cmd: "command -v pdflatex\ncommand -v xelatex\ncommand -v gs\ncommand -v pdftoppm\n# Chọn công cụ đã cài phù hợp với định dạng hình.",
        },
        {
          label: "Render Ví Dụ TikZ, Rồi Mở PNG Để Kiểm Tra Trực Quan",
          cmd: "mkdir -p figure-output\npdflatex -interaction=nonstopmode -halt-on-error -output-directory=figure-output skills/rk-academic-visualize/assets/two-pass-flow.tex\ngs -dSAFER -dNOPAUSE -dBATCH -sDEVICE=pngalpha -r300 -sOutputFile=figure-output/two-pass-flow.png figure-output/two-pass-flow.pdf\n# Mở figure-output/two-pass-flow.png bằng khả năng xem ảnh của agent; kiểm tra đủ năm tiêu chí.",
        },
        {
          label: "Render Mermaid Bằng Công Cụ Đã Cài",
          cmd: "mmdc -i figure.mmd -o figure.png\n# Mở figure.png để kiểm tra. Với SVG, xuất ảnh raster bằng trình duyệt/công cụ vector rồi mở ảnh.\n# Chưa render hoặc chưa mở ảnh để kiểm tra được thì ghi rõ hình chưa được xác minh.",
        },
      ],
      healthCheckTitle: "Kiểm Tra Tính Toàn Vẹn (Health Check)",
      healthCheckDesc: "Chạy bộ kiểm tra tự động để xác nhận tính toàn vẹn frontmatter và liên kết tham chiếu:",
      healthCheckCmd: "python3 scripts/check-suite.py",
      cacheWarning: "Lưu ý quan trọng: Agent nạp kỹ năng vào RAM khi khởi tạo phiên chat. Luôn mở phiên chat mới hoặc khởi động lại Agent sau khi cập nhật hoặc xoá skill.",
    },
    architecture: {
      title: "Nhiều Bài Báo Trong Cùng Một Repo & Ranh Giới Bằng Chứng",
      desc: "Nghiên cứu khoa học thường duy trì nhiều bản thảo, thí nghiệm thăm dò trong cùng một repo. Nếu không có ranh giới rõ ràng giữa các bài báo, AI agent rất dễ gây ô nhiễm chéo dữ liệu.",
      principles: [
        {
          title: "Quy tắc xác định bài báo hiện hành (Active Paper)",
          desc: "Agent phải xác định bài báo hiện hành từ prompt, thư mục làm việc, hoặc file AGENTS.md cục bộ trước khi đọc file hoặc chạy code. Nếu mơ hồ, agent bắt buộc phải hỏi lại.",
        },
        {
          title: "Ranh giới bằng chứng nghiêm ngặt",
          desc: "Bản thảo nháp, script thử nghiệm hay số liệu chưa công bố của bài báo bên cạnh TUYỆT ĐỐI KHÔNG ĐƯỢC dùng làm bằng chứng, baseline hay trích dẫn cho bài báo hiện tại.",
        },
        {
          title: "Kệ tài liệu dùng chung ở chế độ Chỉ Đọc",
          desc: "Thư mục literature/ dùng chung cho cả repo ở chế độ Read-Only. Mọi trích dẫn đưa vào bài báo đều phải được kiểm tra nguồn gốc độc lập.",
        },
      ],
      tree: `my-research-lab/                # Kho lưu trữ gốc của Lab
├── AGENTS.md                   # Quy ước chung toàn lab & chuẩn code
├── literature/                 # Thư viện tài liệu tham khảo (CHỈ ĐỌC)
│   ├── references.bib          # File BibTeX trích dẫn đã kiểm chứng
│   └── pdfs/                   # File PDF tài liệu gốc và preprint
│
├── papers/                     # Không gian riêng cho từng bài báo
│   ├── 2026-vqe-optimization/  # [Bài báo đang làm 1]
│   │   ├── AGENTS.md           # Tuyên bố Active Paper (Mục tiêu, câu hỏi)
│   │   ├── src/                # Mã nguồn thí nghiệm riêng cho bài 1
│   │   ├── data/               # Dữ liệu thô & log rerun riêng cho bài 1
│   │   ├── figures/            # Hình vẽ xuất bản riêng cho bài 1
│   │   └── manuscript/         # Bản thảo bài báo (LaTeX / Markdown)
│   │
│   └── 2026-routing-protocol/  # [Bài báo đang làm 2] - Không gian riêng trong cùng repo
│       ├── AGENTS.md           # Tuyên bố Active Paper cho bài 2
│       ├── src/
│       ├── data/
│       ├── figures/
│       └── manuscript/
│
└── shared/                     # (Tùy chọn) Thư viện toán chung hoặc tiện ích vẽ`,
    },
    coreSkills: {
      title: "6 Kỹ Năng Cốt Lõi (Theo Vòng Đời Nghiên Cứu)",
      desc: "6 kỹ năng vận hành bao quát toàn bộ vòng đời của một bài báo khoa học từ khảo sát tài liệu đến công bố:",
      items: [
        {
          id: "rk-survey",
          stage: "Giai đoạn 01",
          name: "Khảo Sát Tài Liệu & Thẩm Định Nguồn Gốc",
          duty: "Khóa phạm vi tìm kiếm, kiểm tra trích dẫn có thật không, kiểm tra bài bị rút, và tóm tắt bằng chứng theo chủ đề.",
          whenToUse: "Bắt đầu tìm hiểu chủ đề mới, kiểm tra bài báo có thật không, lập bảng so sánh các công trình đi trước.",
          whenNotToUse: "Xếp hạng ý tưởng, thiết kế thí nghiệm, viết bản thảo bài báo.",
          inputs: "Từ khóa nghiên cứu, câu hỏi định hướng, literature/references.bib.",
          outputs: "assets/search-record.md, assets/citation-checklist.md, bảng tóm tắt bằng chứng.",
          gate: "Phạm vi tìm kiếm đã khóa kèm quy tắc dừng rõ ràng. Mọi trích dẫn then chốt phải có DOI hoặc tạp chí/hội nghị thật. Không trích dẫn ảo.",
          promptVi: "Gọi @rk-survey để khảo sát tài liệu về quantum repeater. Kiểm tra nguồn gốc và lập checklist trích dẫn cho 5 bài báo nền tảng.",
          promptEn: "Run @rk-survey to map recent literature on quantum repeaters. Complete a citation check on the top 5 baseline papers.",
          files: "references/search-boundary.md, citation-check.md, evidence-map.md",
        },
        {
          id: "rk-idea",
          stage: "Giai đoạn 02",
          name: "Xây Dựng Giả Thuyết & Đối Lập Bác Bỏ",
          duty: "Định hình câu hỏi nghiên cứu, so sánh với các giả thuyết cạnh tranh, nêu điều kiện bác bỏ và kiểm tra thiên kiến.",
          whenToUse: "Biến trực giác thô thành giả thuyết kiểm chứng được, phản biện với các cách giải thích cạnh tranh.",
          whenNotToUse: "Tìm kiếm tài liệu, viết mã nguồn thí nghiệm hoặc chạy benchmark.",
          inputs: "Bảng tóm tắt bằng chứng và khoảng trống nghiên cứu từ rk-survey.",
          outputs: "assets/hypothesis-record.md, assets/rival-matrix.md, biên bản quyết định Làm tiếp / Dừng.",
          gate: "Điều kiện bác bỏ phải được viết trước khi viết code. Quyết định Làm tiếp / Dừng phải do nhà nghiên cứu duyệt.",
          promptVi: "Dùng @rk-idea để phản biện giả thuyết về thuật toán cắt tỉa mạng nơ-ron, lập bảng giả thuyết cạnh tranh và chỉ rõ điều kiện bác bỏ.",
          promptEn: "Use @rk-idea to stress-test our hypothesis regarding neural network pruning against 3 rival explanations.",
          files: "references/framing.md, hypothesis-quality.md, rivals-and-falsification.md",
        },
        {
          id: "rk-method",
          stage: "Giai đoạn 03",
          name: "Phương Pháp Luận & Đóng Băng Giao Thức",
          duty: "Thiết kế thực nghiệm, chọn mốc so sánh, ước tính cỡ mẫu cần thiết, tính ngân sách máy chạy và khóa giao thức.",
          whenToUse: "Thiết kế thí nghiệm, tính cỡ mẫu tối thiểu, khóa kế hoạch phân tích để tránh chỉnh thước đo sau khi đã có số liệu.",
          whenNotToUse: "Phân tích số liệu kết quả, viết bản thảo bài báo.",
          inputs: "Giả thuyết đã được chấp nhận từ rk-idea.",
          outputs: "assets/method-plan.md (kế hoạch thí nghiệm đã khóa).",
          gate: "Khóa giao thức trước khi chạy: biến số, thước đo, phép kiểm định và điều kiện dừng phải được chốt cứng.",
          promptVi: "Gọi @rk-method để thiết kế thí nghiệm so sánh, ước tính cỡ mẫu cần thiết và khóa file method-plan.md.",
          promptEn: "Apply @rk-method to design the benchmark protocol for our routing algorithm. Calculate sample size and freeze protocol.",
          files: "references/design-choice.md, power-and-precision.md, feasibility-and-freeze.md",
        },
        {
          id: "rk-data",
          stage: "Giai đoạn 04",
          name: "Dữ Liệu Thô & Kiểm Chứng Chạy Lại Độc Lập",
          duty: "Kiểm tra dữ liệu thô, chạy kiểm định thống kê, vẽ biểu đồ xuất bản, phát hiện điểm bất thường và chạy lại từ dữ liệu gốc.",
          whenToUse: "Kiểm tra phân phối file log CSV/JSON, chạy t-test/ANOVA/khoảng tin cậy, tái tạo số liệu trực tiếp từ dữ liệu thô.",
          whenNotToUse: "Tự ý sửa phương pháp đã khóa, viết kết luận bài báo khi chưa chạy lại từ dữ liệu gốc.",
          inputs: "Kế hoạch phương pháp đã khóa (method-plan.md) và dữ liệu thô trong data/.",
          outputs: "assets/analysis-record.md, log chạy lại độc lập, biểu đồ xuất bản.",
          gate: "Bắt buộc chạy lại từ dữ liệu gốc. Không chấp nhận con số hay biểu đồ nào nếu không tái tạo được từ dữ liệu thô.",
          promptVi: "Dùng @rk-data kiểm tra phân phối dữ liệu thô tại data/run-01/, chạy kiểm định thống kê và chạy lại độc lập từ dữ liệu gốc.",
          promptEn: "Run @rk-data to inspect raw data in data/run-01/, test for statistical significance, and verify clean rerun reproducibility.",
          files: "references/inspect.md, test-choice.md, figures.md, anomalies-and-rerun.md",
        },
        {
          id: "rk-write",
          stage: "Giai đoạn 05",
          name: "Soạn Thảo Bản Thảo Cấu Trúc",
          duty: "Soạn thảo bài báo bằng câu khẳng định trực tiếp, mỗi đoạn một ý, đối chiếu mọi khẳng định với bằng chứng, và viết thư trả lời phản biện.",
          whenToUse: "Viết Abstract, Intro, Methods, Results, Discussion; đối soát số liệu; viết thư trả lời phản biện.",
          whenNotToUse: "Tính toán lại số liệu thống kê, làm slide thuyết trình.",
          inputs: "assets/analysis-record.md, assets/method-plan.md, assets/search-record.md.",
          outputs: "manuscript/*.tex hoặc *.md, assets/claim-evidence-record.md, thư trả lời phản biện.",
          gate: "Mọi khẳng định và con số trong bài phải đối chiếu được với log chạy lại hoặc tài liệu trích dẫn đã kiểm.",
          promptVi: "Gọi @rk-write để viết phần Kết quả (Section 4). Đảm bảo mỗi đoạn 1 ý chính và đối chiếu số liệu với analysis-record.md.",
          promptEn: "Use @rk-write to draft Section 4 (Results). Ensure each paragraph has 1 core idea and audit claims against analysis-record.md.",
          files: "references/claim-evidence.md, section-roles.md, paragraph-flow.md, review-and-response.md, writing-style.md, scripts/check-prose.py",
        },
        {
          id: "rk-report",
          stage: "Giai đoạn 06",
          name: "Báo Cáo Định Kỳ & Phổ Biến Kết Quả",
          duty: "Soạn báo cáo tiến độ lab, bản tóm tắt ngắn cho người hướng dẫn hoặc quỹ, và dàn ý thuyết trình bảo vệ.",
          whenToUse: "Báo cáo tiến độ tuần cho lab, tóm tắt đóng góp cho quỹ tài trợ, dàn ý bài thuyết trình hội thảo.",
          whenNotToUse: "Vẽ hình TikZ phức tạp, đưa ra nhận định tiếp thị chưa kiểm chứng.",
          inputs: "Bản thảo bài báo, bản ghi phân tích kết quả, hoặc các mốc tiến độ.",
          outputs: "assets/report-record.md, bản tóm tắt ngắn.",
          gate: "Báo cáo chỉ đưa kết quả đã kiểm chứng thực nghiệm. Mọi suy đoán phải được ghi rõ là suy đoán.",
          promptVi: "Dùng @rk-report lập báo cáo tóm tắt 2 trang cho buổi họp lab tuần này, tập trung vào kết quả thực nghiệm đã kiểm chứng.",
          promptEn: "Use @rk-report to prepare a 2-page progress debrief for our weekly lab meeting covering validated results only.",
          files: "references/report-gate.md",
        },
      ],
    },
    domainSkills: {
      title: "5 Module Mở Rộng",
      desc: "Các module chuyên sâu phục vụ nghiên cứu tính toán và minh họa khoa học:",
      items: [
        {
          id: "rk-quantum",
          domain: "Điện Toán Lượng Tử",
          duty: "Mô hình Hamiltonian, mô phỏng mạch lượng tử tại máy, thuật toán biến thiên (VQE, QAOA), tái dựng trạng thái lượng tử.",
          invariant: "Mặc định chỉ mô phỏng trên máy cục bộ. Muốn chạy chip lượng tử thật trên đám mây thì phải có phê duyệt chi phí trước.",
          promptVi: "Dùng @rk-quantum mô phỏng mạch VQE cho phân tử H2 bằng Qiskit chạy cục bộ trên máy.",
          promptEn: "Use @rk-quantum to build a local statevector simulation of a 12-qubit Heisenberg Hamiltonian using Qiskit.",
          files: "references/model-checks.md, execution-boundary.md, assets/quantum-run-record.md",
        },
        {
          id: "rk-quantum-network",
          domain: "Mạng Lượng Tử",
          duty: "Phân phối liên đới lượng tử, bộ nhớ trạm lặp, định tuyến và lập lịch mạng, kiểm tra ngưỡng độ trung thực.",
          invariant: "Phải kiểm tra giới hạn độ trung thực và trạng thái giao thức trước khi kết luận về thông lượng mạng.",
          promptVi: "Gọi @rk-quantum-network mô phỏng trao đổi liên đới qua chuỗi 4 trạm lặp và tính độ trung thực bị suy giảm.",
          promptEn: "Use @rk-quantum-network to simulate entanglement swapping across a 5-node linear repeater chain and compute fidelity.",
          files: "Quy chuẩn giao thức độc lập (SKILL.md)",
        },
        {
          id: "rk-ai",
          domain: "Trí Tuệ Nhân Tạo & Học Máy",
          duty: "Chia tập train/val/test nghiêm ngặt, phát hiện rò rỉ dữ liệu, cố định hạt ngẫu nhiên, và so sánh công bằng với baseline.",
          invariant: "Không được rò rỉ dữ liệu: chuẩn hoá, điền khuyết và các phép học tham số chỉ được làm trên tập train.",
          promptVi: "Dùng @rk-ai kiểm tra quy trình tiền xử lý để không bị rò rỉ dữ liệu giữa tập train/test và kiểm tra seed cố định.",
          promptEn: "Run @rk-ai to audit our data preprocessing pipeline for temporal leakage and verify fixed seed reproducibility.",
          files: "references/leakage-and-splits.md, evaluation.md, assets/ml-eval-record.md",
        },
        {
          id: "rk-academic-visualize",
          domain: "Minh Họa Khoa Học & Slide",
          examples: "Xem hình TikZ và slide công thức native trong nhật ký cải tiến; bấm ảnh để phóng to",
          duty: "Vẽ hình TikZ, Mermaid và SVG có icon cho bài báo, slide và blog, có giới hạn số chữ, icon và cỡ chữ; làm slide bám nguồn với toán inline native OMML, quyết định visual rõ và nguồn gốc theo từng asset.",
          invariant: "Giữ đúng các bước thuật toán trong nguồn và năm tiêu chí kiểm tra hình. Mỗi slide nội dung mới chọn chart/sơ đồ có pictogram bám nguồn, chừa khoảng hở đủ cho mũi tên, asset có license hoặc bố cục chỉ có chữ với lý do rõ. Làm sạch SVG ngoài trước khi render PNG. Các bộ icon đã pin không cần ghi nguồn trên hình. Chưa render hoặc chưa mở ảnh thì ghi rõ chưa xác minh.",
          promptVi: "Dùng @rk-academic-visualize vẽ luồng hai pass bằng TikZ từ [nguồn]. Giữ đúng các bước, tính khoảng cách theo chiều cao thực, bố trí dây và nhãn loopback dễ đọc, rồi render, mở ảnh và sửa đủ năm tiêu chí trực quan.",
          promptEn: "Use @rk-academic-visualize to draw a two-pass TikZ flow from [source]. Preserve its stages, use actual node heights, route and label loopbacks clearly, then render, open the image, and fix all five visual checks.",
          files: "references/figure-constraints.md, references/illustration-guide.md, references/style-guide.md, references/visual-assets.md, references/icon-sources.json, scripts/inject-math.py, scripts/inject-morph.py, scripts/check-deck.py, scripts/check-visual-plan.py, scripts/check-svg-layout.py, scripts/icon-url.py, scripts/register-icon.py, scripts/sanitize-svg.py",
        },
        {
          id: "rk-explain",
          domain: "Trang Giải Thích Bài Báo",
          duty: "Giải thích một bài báo bằng một trang HTML mở được offline: phương pháp, công thức kèm ví dụ tính tay, phần tương tác, kết quả, giới hạn và bài tập. Nút cố định ở góc mở mục lục.",
          invariant: "Mọi con số, công thức và khẳng định phải truy được về bài báo trước khi lên trang. Ví dụ tự đặt được ghi rõ. Bài chưa công bố chỉ để trên máy.",
          promptVi: "Dùng @rk-explain làm trang HTML giải thích bài báo [paper.pdf] cho người ngoài ngành, có ví dụ tính tay và hình có icon.",
          promptEn: "Use @rk-explain to build an HTML explainer of [paper.pdf] for graduate students outside the field, with worked examples and icon-led figures.",
          files: "references/page-structure.md, references/explanation-style.md, assets/explainer-template.html, assets/explain-record.md, assets/example/, scripts/build-page.py, scripts/check-page.py",
        },
      ],
    },
    playbook: {
      title: "Kịch Bản Nghiên Cứu Thực Chiến Toàn Diện",
      desc: "Quy trình 6 tuần, mỗi giai đoạn bàn giao file kết quả rõ ràng từ ý tưởng đến bài báo hoàn chỉnh:",
      steps: [
        {
          phase: "Tuần 1",
          skill: "rk-survey",
          title: "Khảo Sát & Thẩm Định Nguồn Gốc",
          desc: "Lọc bài báo, kiểm tra DOI thật qua cơ sở dữ liệu, khóa ranh giới tìm kiếm và xuất file assets/search-record.md.",
        },
        {
          phase: "Tuần 2",
          skill: "rk-idea",
          title: "Phản Biện Ý Tưởng & Giả Thuyết",
          desc: "Định hình câu hỏi nghiên cứu, lập bảng giả thuyết cạnh tranh, chỉ rõ điều kiện bác bỏ và xuất assets/rival-matrix.md.",
        },
        {
          phase: "Tuần 3",
          skill: "rk-method",
          title: "Khóa Giao Thức Thí Nghiệm",
          desc: "Ước tính cỡ mẫu cần thiết, chốt thước đo và mốc so sánh, rồi khóa file assets/method-plan.md trước khi chạy máy.",
        },
        {
          phase: "Tuần 4",
          skill: "rk-ai / rk-quantum + rk-data",
          title: "Chạy Thực Nghiệm & Chạy Lại Độc Lập",
          desc: "Chạy mô hình/mô phỏng, kiểm định thống kê và ghi nhận kết quả chạy lại từ dữ liệu gốc vào assets/analysis-record.md.",
        },
        {
          phase: "Tuần 5",
          skill: "rk-write",
          title: "Soạn Thảo Bản Thảo Cấu Trúc",
          desc: "Viết bài theo quy tắc mỗi đoạn một ý, đối chiếu mọi khẳng định với bằng chứng và xuất assets/claim-evidence-record.md.",
        },
        {
          phase: "Tuần 6",
          skill: "rk-academic-visualize + rk-report",
          title: "Minh Họa & Báo Cáo Bảo Vệ",
          desc: "Render và mở ảnh sơ đồ kiến trúc để kiểm tra, sửa và render lại khi có lỗi, dựng slide bám nguồn và lập bản tóm tắt trong assets/report-record.md.",
        },
      ],
    },
    cheatsheet: {
      title: "Bảng Tra Cứu Nhanh & Mẫu Prompt Thực Chiến",
      desc: "Tra cứu kỹ năng tương ứng với vấn đề bạn đang giải quyết và câu lệnh mẫu copy được ngay:",
      headers: ["Mục Tiêu / Nhiệm Vụ", "Kỹ Năng Cần Gọi", "Mẫu Câu Lệnh Thực Chiến"],
      rows: [
        {
          task: "Kiểm tra bài báo có thật không, có bị rút không",
          skill: "rk-survey",
          prompt: "@rk-survey kiểm tra nguồn gốc và DOI cho bài báo [Tên bài/DOI]",
        },
        {
          task: "Khảo sát tài liệu có hệ thống",
          skill: "rk-survey",
          prompt: "@rk-survey lập bản đồ chứng cứ và xác định ranh giới tìm kiếm về [Chủ đề]",
        },
        {
          task: "Phản biện giả thuyết với các cách giải thích cạnh tranh",
          skill: "rk-idea",
          prompt: "@rk-idea đánh giá giả thuyết và lập bảng giả thuyết cạnh tranh cho bài toán [Vấn đề]",
        },
        {
          task: "Thiết kế thí nghiệm và chống p-hacking",
          skill: "rk-method",
          prompt: "@rk-method thiết kế benchmark và đóng băng giao thức cho mô hình [Tên]",
        },
        {
          task: "Kiểm định thống kê & rerun từ dữ liệu thô",
          skill: "rk-data",
          prompt: "@rk-data kiểm định thống kê và chạy rerun độc lập từ thư mục [data/raw-path]",
        },
        {
          task: "Viết phần bài báo kèm đối soát số liệu",
          skill: "rk-write",
          prompt: "@rk-write viết Section 4 (Kết quả) theo nguyên tắc 1 ý/đoạn, đối chiếu với analysis-record.md",
        },
        {
          task: "Soạn thư phản hồi phản biện (Rebuttal)",
          skill: "rk-write",
          prompt: "@rk-write soạn phản hồi từng điểm cho nhận xét của Reviewer 2: [Nội dung nhận xét]",
        },
        {
          task: "Báo cáo tiến độ tuần cho buổi họp Lab",
          skill: "rk-report",
          prompt: "@rk-report lập tóm tắt tiến độ 2 trang dựa trên các kết quả đã kiểm chứng",
        },
        {
          task: "Mô phỏng thuật toán lượng tử VQE cục bộ",
          skill: "rk-quantum",
          prompt: "@rk-quantum mô phỏng cục bộ thuật toán VQE cho Hamiltonian [Công thức] bằng Qiskit",
        },
        {
          task: "Mô phỏng định tuyến mạng lượng tử repeater",
          skill: "rk-quantum-network",
          prompt: "@rk-quantum-network đánh giá fidelity phân phối vướng víu qua chuỗi repeater",
        },
        {
          task: "Kiểm tra rò rỉ dữ liệu học máy (Data leakage)",
          skill: "rk-ai",
          prompt: "@rk-ai rà soát pipeline tiền xử lý để phát hiện data leakage train/test",
        },
        {
          task: "Vẽ luồng hai pass bằng TikZ và kiểm tra trực quan",
          skill: "rk-academic-visualize",
          prompt: "@rk-academic-visualize vẽ luồng hai pass từ [nguồn], giữ đúng các bước, tính khoảng cách theo chiều cao thực, render và mở ảnh rồi sửa đủ năm tiêu chí trực quan",
        },
        {
          task: "Giải thích một bài báo bằng một trang HTML",
          skill: "rk-explain",
          prompt: "@rk-explain làm trang HTML giải thích [paper.pdf], có ví dụ tính tay và hình có icon",
        },
      ],
    },
    antipatterns: {
      title: "Các Cạm Bẫy (Anti-Patterns) & Cơ Chế Phòng Vệ",
      desc: "Những sai lầm kinh điển khi dùng AI làm khoa học và cách Research Kit ngăn ngừa:",
      items: [
        {
          name: "Bịa đặt trích dẫn (Citation Hallucination)",
          problem: "Mô hình ngôn ngữ tự động bịa ra tên tác giả, tên tạp chí nghe rất thuyết phục nhưng không có thật.",
          safeguard: "rk-survey bắt buộc kiểm tra mã định danh DOI thật. Tài liệu không truy xuất được bản gốc không được đưa vào bài báo.",
        },
        {
          name: "Thêu dệt giả thuyết sau khi có số liệu (P-Hacking & HARKing)",
          problem: "Thử nghiệm nhiều thước đo cho đến khi đạt p < 0.05 rồi mới quay lại viết giả thuyết như thể mình đã đoán trước.",
          safeguard: "rk-method áp dụng cơ chế Đóng băng giao thức (Protocol Freeze) với file method-plan.md trước khi chạy thực nghiệm.",
        },
        {
          name: "Quá tải bộ nhớ thường trực (Context Bloat)",
          problem: "Các bộ kỹ năng khổng lồ (>160 kỹ năng) chiếm dụng hơn 14.000 token (>7% ngữ cảnh) làm loãng sự tập trung của AI.",
          safeguard: "Research Kit giới hạn dưới 1.000 token (<0,50%), dành trọn vẹn hơn 99,5% không gian cho dữ liệu thô, bài báo gốc và mã nguồn.",
        },
        {
          name: "Ô nhiễm chéo giữa các bài báo (Cross-Contamination)",
          problem: "Agent làm việc trên bài A nhưng vô tình lấy số liệu thử nghiệm của bài B trong cùng một repository.",
          safeguard: "Khai báo bài báo đang làm qua AGENTS.md để giữ ranh giới dữ liệu và bản thảo giữa các bài trong cùng một repo.",
        },
      ],
    },
  },
};
