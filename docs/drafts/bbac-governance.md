---
id: bbac-governance
title: Boss-based access control
layer: authority
prerequisites: [boss, king, data-object, potential-information-content]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Boss-based access control

> **Concept Primer.** Boss-based access control is the socio-technical rule for raw data. The data is the King’s. Nobody self-authorises. A boss grants a user the least revealing dataset that can do the task. Guards monitor. The live control is that grant, logged and reviewable.

The programme site and briefing slides name this approach BBAC. September ADR 0005 deferred full BBAC, guards, and revocation graphs. The empty file `docs/concept-notes/bbac-governance.md` currently blocks the graph. This draft is a proposed filling. It is not yet an accepted ConceptNote.

Site principles, kept as source claims: all data is available to users in the sense that the catalogue can be known; access decisions are made by boss characters; users should choose the minimum potential information content for the task; users should self-impose restrictive conditions; metadata records risk and alternatives; requests and responses are logged; guards watch for inappropriate access and can intervene. A boss may be a superior or another assigned role.

December wording: the grant is an authority from a boss to a user. Capability remains the seL4 token. Information uses need-to-know lists. Data uses this boss grant. Mixing the two is how a briefing starts promising payload reads the data rule never granted.

The sources leave the guard hierarchy, the log format, and the join to September’s data marker-read unsettled. This draft does not invent those mechanisms.

## Tie-in to Helen and Alice

When Helen admits Alice, D1 and D3 change. Those writes are data mutates. Alice’s later discovery uses D5. None of those objects is Alice’s authored information. Alice may not read a data payload merely because she can see a name. Helen’s **any** covers the founding acts. Alice needs a covering authority from a boss.
