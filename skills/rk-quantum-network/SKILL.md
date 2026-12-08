---
name: rk-quantum-network
description: "Specify and evaluate a quantum-network service: entanglement requests, Bell or GHZ delivery, repeaters, memory, routing, and scheduling. Use when the claim is about protocol behavior under a network load. For a local circuit or open-system model with no network protocol, use rk-quantum."
license: Apache-2.0
metadata:
  author: vinhnt
  version: "2.0.0"
  stage: "04-analysis"
---

# Quantum network

Define the service before the protocol. A network claim needs a quantum-resource model and a classical control model. This skill does not require a particular simulator, topology generator, or venue template.

## Active paper

Resolve the active paper from the request, working directory, or local `AGENTS.md`. Read its notes before editing files or stating results; use only that paper's service contract, baselines, and ablations. Ask if multiple papers fit.

Leave sibling papers untouched (never reuse their unpublished protocols, demand models, code, or metrics). If shared simulator code is allowed by the project, copy it into the active paper and treat the copy as owned there. Store new files where this paper already keeps that artifact; for a new project without a layout, default to numbered workflow folders (`00-admin/`, `01-literature/`, `02-design/`, `03-data/`, `04-analysis/`, `05-manuscript/`, `06-outputs/`, `99-archive/`) with a root `AGENTS.md`. A local circuit or master-equation check with no network protocol belongs to `rk-quantum`.

## Working language

Keep these instructions in English. Write chat replies, questions, and internal notes in the user's language (continuing the paper's existing note language, or asking if they conflict). Write naturally as a note to a colleague, keeping skill field names and established English research terms intact. Draft manuscripts, figure labels, and slides in the artifact's language (ask first if unclear).

## Protocol contract

State who requests entanglement, between which endpoints, in what form, and with what fidelity, timing, and success rule. Specify topology, loss, per-attempt success and duration, memory capacity and decoherence, communication-qubit limits, local gate time and error, classical latency, contention, arrivals, and deadlines. Label measured parameters, literature parameters, and assumptions separately. Say whether fidelity comes from a state, a statistical estimate, or a proxy.

Trace a request from arrival to completion or failure: link generation, heralding, reservation, swapping, fusion or purification when used, classical acknowledgements, expiration, release, and retry. Name who owns each qubit or memory slot. Check that a resource is not consumed twice, leaked after failure, or delivered before the required quantum operation and classical message exist. Pair fidelity is not the fidelity of a delivered multipartite state.

## Fair comparison

Hold offered load, hardware budget, topology, noise, fidelity threshold, and simulator rules fixed across methods. If a baseline has different resources, normalize or disclose that. Include one simple baseline and the ablations that isolate the proposed mechanism. Start from a tiny deterministic trace, then stochastic replicates with independent seeds (prefer sandboxed/worktree runs so baseline traces stay intact). Do not present a pilot as a confirmatory result.

Measure the requested service: completed requests, throughput, delay and tail, fidelity at delivery, expiry, memory occupancy and age, and control overhead when it matters. State denominators. Report uncertainty and sensitivity to load, decoherence, latency, success probability, and capacity. Check whether a gain comes from an unrealistic buffer, free entanglement, omitted classical delay, or a different demand model.

## Deliver

Return the service contract, baseline and ablation matrix, reproducible configuration, invariant checks, results with uncertainty, and the regime where the conclusion holds or fails. Store evaluation records in this paper's analysis folder (or `04-analysis/` in a new workspace). A simulator is evidence for its assumptions, not deployment performance.

[RFC 9340](https://www.rfc-editor.org/rfc/rfc9340.html) and [RFC 9583](https://www.rfc-editor.org/rfc/rfc9583.html) are useful architecture references. They are informational, not a required implementation. Verify current literature before a novelty claim.
