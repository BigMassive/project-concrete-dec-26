---
id: spacetime-sync
title: Spacetime synchronisation
layer: node-track
prerequisites: [space-time, node]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Spacetime synchronisation

> **Concept Primer.** Clocks are part of the foundation. A timestamp without a drift bound is incomplete. Position and time mix. Disconnect is a normal open interval. Shared time lets nodes compare claims about the same piece of the world.

The programme site: clocks orchestrate chips, stamp events, and matter for security; distributed fusion needs synchronised clocks; relativistic effects appear once clocks are accurate enough. September’s programme map: an accurate on-node clock is paper; clock sync is first-class. Briefing slides: do not forget the clocks. The consulted papers develop optical clocks, holdover, and position-time fusion in much more detail. This note takes the foundational idea and leaves the testbed, procurement, and device roadmap in that paper.

September also keeps god-view distinct from node belief for position. A node’s estimate is not automatically the world’s fact.

The CONCRETE clock standard, the national time tie, and the lab stand-in are still open. The lab path uses ordinary machine time on TCP/IP, labelled as lab. [DWDM](dwdm.html) is a candidate physical underlay for clock sync, including a path shared with RINA. [Technology](technology.html) records that clocks and fibres will change.

## Tie-in to Helen and Alice

Helen’s genesis and Alice’s login are intervals on one laptop. The current beat does not yet show two nodes comparing timestamps. A two-node circle needs a labelled clock story. A briefing must not treat laptop wall-clock time as the product synchronisation service.
