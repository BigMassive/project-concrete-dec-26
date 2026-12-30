---
id: information-security
title: Information security
layer: objects
prerequisites: [info-object]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Information security

> **Concept Primer.** The primary purpose of information security is to maintain a need-to-know boundary: who is in, and who is out. People make those decisions, and the decisions change. The need is socio-. The enabling support is technical.

Every piece of [information](info-object.html) carries metadata that includes who may access it. The material is cryptographically locked from anyone who does not meet that criterion. Extra limits, such as location, may tighten the rule further.

Classification badges such as OFFICIAL and SECRET may remain. They are broad impact labels. They are not the live control. The live control is the reader list the system can enforce. All information can sit in one environment. That is multi-level security in the useful sense: the system tracks and enforces need-to-know, rather than relying on ink and handling rules alone.

September’s info object carries a read tree and a write tree. That is the lab form of the same idea. `everyone` means every user public key on this circle’s D1, read live.

Need-to-know is not the data rule. Raw data access is a boss grant. An information read tree is not a substitute for that grant. A data marker is not a substitute for a reader list. Live [Boss-based access control](bbac-governance.html) is the data path.

Write permission, impact statements, and version history belong with the same information object. People come and go from access lists as the information and the risk change. The system can record who was allowed to know at which point.

How location limits, nested readerships, and Wendy-link lists join the September trees is still open. This note does not invent that join.

## Tie-in to examples

Alice authors an information object in [Helen-Alice](helen-alice.html) and may later change who can read it. Helen can still resolve the name. A reader who is not on the list must not receive the bytes. Godot must not show a local copy to a person the backend refused.
