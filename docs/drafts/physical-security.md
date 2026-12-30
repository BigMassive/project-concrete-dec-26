---
id: physical-security
title: Physical security
layer: node-track
prerequisites: [trusted-hardware, distributed-security]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Physical security

> **Concept Primer.** Without physical security, we cannot trust that our hardware has not been messed with. CONCRETE, unlike approaches that treat digital security as a separate stack, has to combine digital and physical security into a whole.

[Trusted hardware](trusted-hardware.html) asks whether a machine is what it claims to be, whether it has been tampered with, and whether it does what is expected. Those questions fail if anyone can open the box, swap a chip, steal a node, or stand unobserved beside it. Physical security is the part of the whole that keeps that from being an unexamined assumption.

Digital measures still matter. Keys, [authority](authority.html), [capability](capability.html), [seL4](sel4.html) isolation, and [CHERI](cheri.html) bounds do not survive a machine that has been quietly altered. Physical measures do not replace those digital checks. The two have to work together.

## Digital and physical as one security whole

[Distributed security](distributed-security.html) already says many mechanisms work together, and that each may be compromised. Physical security is one of those mechanisms. A camera on a rack, a locked room, a security gate, a dongle, a biometric reader, and a track of who entered a building can each add evidence. None of them, alone, makes hardware trustworthy.

Security gates are one example. A gate can record who passed, refuse a person who should not enter, and join that fact to the digital account of who may use a node or see a screen. A gate is not a substitute for a covering grant. A grant is not a substitute for knowing that the hardware behind the gate is still the hardware the circle thinks it is.

The same join runs the other way. CONCRETE nodes can help monitor other CONCRETE nodes. A background check that a device is still plugged in and running makes tampering harder. A camera on the space makes it harder still. Hardware identity names the box. Physical security helps keep that name attached to an unaltered machine.

Building access and CONCRETE access are not two unrelated worlds. The same identity evidence can serve both: something I own, something I am, somewhere I have been. Screens can be obscured when someone without need-to-know is nearby. Those joins are still open. This note does not invent the sensor set or the grant rule.

## What this note does not settle

The gate protocol, the lock standard, the camera rules, and the join from a physical event to an authority check are still open. Spatial security, as a draft, treats room, building, and base as live constraints. That draft is not a live note. This note does not invent those mechanisms.

September’s lab does not run trusted hardware, and it does not run a physical-security overlay. The Helen and Alice beat shares one laptop.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), the laptop is node-1. The beat does not yet ask whether that laptop has been opened, swapped, or left unattended. A later telling can add the room, the door, and the gate. Until then, a console secret is not physical security.

[North Sea Drift](north-sea-drift.html) already depends on sensors and clocks on real machines. A fused track that trusted those machines without a physical account of tamper would invent a confidence the hardware does not have.

[Manufacturing](manufacturing.html) already spans several organisations and sites. A shared workflow that ignored gates, stores, and unattended machines would leave the digital grants standing on untrusted boxes.
