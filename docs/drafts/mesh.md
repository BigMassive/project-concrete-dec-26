---
id: mesh
title: Mesh
layer: names
prerequisites: [node]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Mesh

> **Concept Primer.** A mesh is a set of nodes that can cooperate. Product architecture does not require a privileged centre. Centralised overlays can sit on a distributed mesh. The reverse does not hold.

September vocabulary: a mesh is a set of nodes that can cooperate, with no requirement for a privileged centre as product architecture. Briefing slides: the system is fundamentally distributed and decentralised; centralised approaches can be overlaid. Later paper: independent parties must combine measurements without months of prior alignment.

A Circle of Trust is one authority domain on that mesh. Many circles are many instances. The lab harness may use a supervisor. That supervisor is labelled harness. It is not the product centre of the mesh.

The sources do not settle how a mesh is named, how a node joins a mesh before it joins a circle, or how RINA layers sit on the mesh. RINA remains the programme networking path. The first lab path remains TCP/IP.

## Tie-in to Helen and Alice

Helen and Alice currently share one laptop, so the beat does not yet show a multi-node mesh. The circle they found is still meant to live on a mesh of nodes. A briefing that treats the lab supervisor as the mesh authority has imported a harness residue.
