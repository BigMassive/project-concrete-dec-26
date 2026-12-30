---
id: rina
title: RINA
layer: node-track
prerequisites: [circle-of-trust, distributed-and-decentralised]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# RINA

> **Concept Primer.** RINA is the Recursive InterNetwork Architecture: communication as distributed IPC. In CONCRETE it is the programme networking path. The lab path is TCP/IP. A TCP harness must be labelled as a harness.

RINA sits on a [distributed and decentralised](distributed-and-decentralised.html) base. Communication is treated as distributed inter-process communication, not as a pile of addresses that happen to reach a machine.

TCP/IP became the ordinary path for linking machines. Early design decisions still shape today’s networks. Those standards open a large attack surface. They also limit capability that a CONCRETE network needs.

## What the programme path has to carry

RINA is the place for networking that TCP/IP currently handles poorly:

- **Security reasoning.** A smaller attack surface, and a clearer account of who can talk to whom.
- **Quality of service.** Network-wide guarantees still meet factors outside any one developer’s control. The model still gives more room to manage performance.
- **Multi-homing.** A device can sit on more than one network at once, and use those paths together. Resilience and redundancy follow.
- **Mobile and disrupted connections.** Nodes that join, leave, or lose a link are ordinary, not a special overlay.
- **Probabilities in user space.** Networking is never perfect. Users need to see the implications of those probabilities.
- **User influence over routes.** People need a way to describe or influence routing, including the security and risk of the links and nodes a path would use.

Naming matters. A process, and the hardware it runs on, need identities that access control can name. That is the golden thread across a distributed landscape. [Hardware identity](hardware-identity.html) and [trusted hardware](trusted-hardware.html) sit with that naming. The join between those names and seL4 IPC is still open.

This prototype will not specialise beyond **RINA** for now. RINA is the programme networking path.

A [Circle of Trust](circle-of-trust.html) is not a RINA layer. D2 admission of a node endorsement key is a circle fact. Enrolment on a network layer would be a different fact.

The lab harness may use TCP/IP. That is a harness fact. [IPFS](ipfs.html) and [IOTA](iota.html) in the lab currently ride that harness path.

Financial-style management of networking resources is still open.

Packet switching is not the only way to move data. [Physical data movement](physical-data-movement.html) and one-way paths exist. Those paths do not remove the need for a programme networking architecture.

[DWDM](dwdm.html) is a candidate physical underlay for RINA: many light channels on one fibre. [Technology](technology.html) records that the underlay will change.

## Tie-in to examples

[Helen-Alice](helen-alice.html), on one laptop, does not need RINA to found a circle or to log in. A second node needs a labelled network path. The beat runs on the lab harness over TCP/IP.

[North Sea Drift](north-sea-drift.html) already has four parties that must cooperate when links are incomplete. That is a networking problem as well as a measurements problem.
