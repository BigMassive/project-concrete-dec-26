---
id: no-self-authorise-data
title: You cannot self-authorise access to data
layer: authority
prerequisites: [principles, kings-data, authority]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# You cannot self-authorise access to data

> **Concept Primer.** A user cannot self-authorise access to data. Access decisions are made by bosses. A boss granting access does not thereby gain that access. A person may still self-restrict.

This is a sub-principle of [Principles](principles.html). It sits with [It's the King's data not yours](kings-data.html). The author’s present wording is the title of this note.

The programme site’s data-security page lists this as the second BBAC principle: you cannot self-authorise access to data. The same page says access decisions are made by boss characters, and that there are no other embedded access rules for this data path. Briefing slides say nobody can self-authorise access to data. Final authority comes from the boss.

Live [Boss-based access control](bbac-governance.html) already carries this rule. This note is the principle. The live BBAC note remains the fuller account. If this draft and that live note disagree, the live note wins.

## What self-authorise does not mean

Live BBAC already says a person may act as their own boss to self-restrict. The access-control page also allows a user to add restrictions to themselves. Self-restricting is not self-authorising. A user may tighten a grant they already hold. A user may not mint the grant.

Information is a different path. Users self-manage need-to-know for information. That reader list is not a way to self-authorise raw data.

Live [Authority](authority.html) already says nothing on the critical path proceeds without a covering authority. Live [Capability](capability.html) keeps capability for the seL4 token. December uses **authority** for the user grant.

The charter currently says an authority is what one user gives to another user. Live BBAC follows the present wording: from a boss to a user. This principle needs a boss, or King, as the grantor. The charter sentence stays until the author chooses.

## Open points

The sources do not settle the boss hierarchy, the guard hierarchy, or how a first boss appears except through the bootstrap authority.

They do not settle how a user asks for data, or how a refusal is shown, beyond the lab’s fail-closed check.

The consulted papers do not discuss this principle.

## Tie-in to examples

Alice may run a workspace she has been granted. She may not run W1. The denial is the missing covering authority. If Alice runs W1, a boss grant has been skipped. OTP fails closed. Godot shows that denial. Helen can run W1 because she holds the bootstrap authority **any**, not because W1 is unlocked.

Alice cannot admit herself, and she cannot grant herself Helen’s data. A second user who can do Helen’s mutate has broken this principle, whatever the console shows.
