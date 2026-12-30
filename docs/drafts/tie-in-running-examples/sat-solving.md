---
id: sat-solving
title: SAT solving
layer: node-track
prerequisites: [maths, possibilia, scoped-close, lean4-kernel]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# SAT solving

> **Concept Primer.** SAT solving asks whether a set of constraints can still be satisfied. If they can, a remaining possibility still fits. If they cannot, the constraints conflict. **SAT solving** is the working name for that check. Z3 is one SMT solver named by the consulted papers. SMT extends SAT with theories such as numbers and intervals.

A circle often holds more than one remaining reading. [Possibilia](possibilia.html) are the histories still compatible with the evidence a party holds. The programme site says a 4D ontology can represent anything actually or possibly real in space-time, including possible futures. A SAT or SMT check asks a narrower question: given the declared constraints, does any of those remaining candidates still fit?

[Scoped close](scoped-close.html) already says a claim may be treated as settled only inside a declared scope. Two parties may compare claims only where their space-time pieces overlap. The check on that overlap is whether a candidate still exists. A failed check is information. It does not, by itself, rewrite either party’s picture.

## SAT, SMT, and Z3

SAT is the Boolean satisfiability problem: can a set of true-or-false constraints all hold at once? SMT, satisfiability modulo theories, keeps that question and adds theories a Boolean formula cannot carry alone, such as arithmetic, intervals, and equalities.

The consulted papers name automated SMT solvers, such as Z3 or cvc5, verified via Lean 4 proof reconstruction. They say those solvers search space-time variables to see whether valid candidate possibilia exist in an overlap (SAT), or to extract a minimal set of conflicting rules (UNSAT core). The same papers also mention FPGA or ASIC SAT engines for runtime overlap checks. Those hardware claims stay in the papers. This note does not adopt them as product architecture.

December already has a placeholder, `prototypes/smt-overlap-sim/`. It is meant to check that an authority covers a mutate, that a ContentHead matches a cited commit, and that two space-time pieces overlap. No solver is wired yet. The Lean 4 kernel track is the formal twin of the documentation graph. The papers place Lean reconstruction beside an SMT answer. The sources do not yet settle how a Z3 result and a Lean proof share a check on a live node.

September’s lab has no SAT or SMT solver. The programme site does not name SAT, SMT, or Z3.

## Possible futures

Live [Possibilia](possibilia.html) talks mainly about remaining readings of what a circle already did. The consulted papers use possibilia more widely: candidate 4D worlds, including future trajectories consistent with current observations. The programme site’s 4D page includes possible futures. The 4D and composable-plans drafts use that wider reading. Those drafts are not live. The live possibilia note wins until the author chooses to widen it.

A possible future is still a candidate that must fit the evidence and the declared constraints. SAT solving is one way to ask whether that fit still exists. It does not choose which future a party will pursue. A scoped close, under an authority, is still the place a decision is made.

## Category theory

The programme site has a long-lead activity on applied category theory. It treats the mathematical foundations of computing as sitting with applied physics and mathematics. The claimed benefits include software coherence, interoperability, composability, and support for plans within plans. End users need not follow that mathematics directly.

The consulted papers use sheaves, toposes, and cohomology when local views join. Those names stay in the papers until the author chooses a CONCRETE spelling. The composable-plans draft claims category theory as the composition of possible futures into plans. That draft is not live.

SAT solving is not that composition. Category theory, on the programme site, is about lawful combination: plans within plans, and coherent structure. SAT solving is a check on a candidate combination: do the constraints still admit a remaining possibility? The sources do not yet say that a SAT solver is the category-theoretic join, or that category theory replaces the solver.

[Maths](maths.html) already says CONCRETE needs shared mathematical standards, and that a calculation must not depend on which node ran it. A SAT or SMT check is that kind of shared calculation. Two nodes that ask the same constraint question should not get two answers because they used two hidden solvers.

## Open points

The sources do not settle Z3 against cvc5, or against another solver.

They do not settle whether a node must reconstruct a Lean 4 proof from every SMT answer.

They do not settle hardware SAT engines.

They do not settle the encoding of a space-time overlap, a remaining possible future, or a design constraint as a solver formula.

They do not settle the join between a SAT or SMT check, Quantale fusion, and category-theoretic composition.

Live [Scoped close](scoped-close.html) does not name a solver. The scoped-close draft says a solver may later check whether any remaining history still fits an overlap, and that the sources do not yet settle the solver. This note names the check. It does not change the live scoped-close note.

## Tie-in to running examples

Alice’s denied W1 run is a fail-closed authority check. It is not yet a SAT problem. A later check could ask whether any covering authority still exists for that principal, that verb, and that resource. The current lab beat does not run that solver. If Godot showed a local success, the veneer would have skipped the check, whatever a solver might later say.

## Tie-in to North Sea Drift

The consulted papers use Operation North Sea Drift as the overlap scene: agreeing canister tracks may join (SAT), while a discrepancy on canister 12 is kept as a conflict (UNSAT core). Live [North Sea Drift](north-sea-drift.html) already keeps that conflict on the overlap and lets the rest of the join stand. This note does not add a solver to that scene. It names the check the papers used there.
