---
id: boss
title: Boss
layer: authority
prerequisites: [authority]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Boss

> **Concept Primer.** A boss is a role that grants authority to a user. Boss is a loose term: a hierarchical superior, a project lead, a controller, or a parent. There can be many bosses. A person may also act as their own boss to self-restrict.

September vocabulary: a boss mints or delegates the grant. The exact hierarchy, including guards, is out of scope until modelled. Briefing slides and the programme site: users receive authorities from bosses whose own bounds are themselves limited. A boss granting access does not thereby take that access for themselves.

December keeps **authority** for that grant from a boss to a user, and **capability** for the seL4 token. Briefing slides still often say capability for the grant. That older spelling is labelled when it appears.

The charter currently says an authority is what one user gives to another user. This draft follows the author’s present wording: from a boss to a user. The two sentences need a later charter choice.

The sources do not settle the full boss hierarchy, or how a first boss appears except through the bootstrap authority.

## Tie-in to Helen and Alice

Helen, as King, is the first boss of the fresh circle. She admits Alice and can grant Alice ordinary authorities. Alice does not become a boss merely by logging in. If Alice runs W1, a boss grant has been skipped.
