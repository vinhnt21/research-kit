---
name: rk-quantum
description: "Check a local quantum model (circuits, dynamics, variational algorithms, simulator versus hardware). For entanglement distribution, repeaters, memory, routing, or scheduling use rk-quantum-network. For tables already computed use rk-data."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "04-analysis"
---

# Check a local quantum model

Judge whether a quantum calculation is a well-posed model, and whether its evidence is a local simulation or a hardware observation. Start from the physical question and the observable. Keep an analytic expectation, a simulation, and a device result as separate evidence. This skill does not require a particular software stack.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished text, numbers, code, or citations). A shared read-only literature shelf may be consulted after verifying each source for this paper. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Route

Entanglement distribution, repeaters, memory, routing, or scheduling belongs to `rk-quantum-network`. A numeric table that is already computed belongs to `rk-data`.

Open one of these only for the branch in front of you:

- Model validity, idealization, and invariants: [model checks](references/model-checks.md).
- Local simulator versus paid or remote hardware, and what the run can prove: [execution boundary](references/execution-boundary.md).
- After any run that will be cited: [quantum run record](assets/quantum-run-record.md).

## Procedure

1. Resolve the active paper and read its scientific notes before editing its files or stating a quantum result.
2. Name the system, the observable, and what the model idealizes. Separate classical data and any optimization loop from the quantum subroutine.
3. Follow the model checks. Pass a tiny solvable case and the invariants that apply before a large run. Prefer sandboxed or worktree-isolated execution for new simulation scripts. A broken invariant is a model or calculation warning, not a discovery.
4. Follow the execution boundary before leaving a local simulator. Credentials and hardware spend require explicit authorization.
5. When a shot count, a seed, or a noise option is not already settled here, read the current official documentation of the library this project uses (prefer documentation MCP tools or official docs when available). Keep the dependency versions the project already has.
6. Fill the run record (in this paper's analysis folder or `04-analysis/` in a new workspace) with the model, the backend, the seed, the shots or trajectories, and the observable. Report those fields, the invariant checks, the uncertainty, failed runs, and whether the evidence is local simulation or hardware. A simulation supports the declared model only. It does not establish unconditional quantum advantage.
