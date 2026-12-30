---
id: technology
title: Technology
layer: programme
prerequisites: [computing-pre-history]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Technology

> **Concept Primer.** Technology will change over time. CONCRETE needs to look at both the present and the near future. A foundation that freezes today’s chips, fibres, and machines will become another inheritance. This note is the pointer for that duty. Particular devices sit in later notes.

[Computing pre-history](computing-pre-history.html) already says today’s landscape is a history of choices. A designed thing can be kept, or it can be changed. This note is the forward half of that sentence: the devices CONCRETE can use now, and the devices that may arrive soon, will not stay still.

## Present and near future

The present is what can be built, bought, and reasoned about now: ordinary processors, specialised chips, trusted hardware, fibre, clocks, and the lab stand-ins that currently carry the prototype.

The near future is what is already visible enough to plan for, without pretending it has arrived: denser photonics, reconfigurable chips, different number bases, tighter clocks, and machines whose trust story is not yet settled.

CONCRETE should look at both. A foundation that only describes today’s laptop will miss the next machine. A foundation that only describes a hoped-for machine will not run.

## Change is a requirement, not a surprise

Hardware, networks, and clocks move. Supply chains move. What counts as a trustworthy chip this decade may be ordinary, or obsolete, in the next. [Maths](maths.html) already says CONCRETE will remain an engineering standards approach. Technology is the physical side of that same humility.

A ConceptNote about a particular device should say what that device is for, and should not pretend the device is the last word. When a later chip, fibre, or clock changes the facts, the note can change. The duty to look again stays.

## Where the particular technologies sit

This note does not catalogue every device. It is the place other technology notes can point back to.

- [Photonics and chips](photonics-and-chips.html) covers light on a chip, specialised processors, FPGAs, and the potential of ternary chips.
- [DWDM](dwdm.html) covers many light channels on one fibre, as an underlay for networking and time.
- [Trusted hardware](trusted-hardware.html), [CHERI](cheri.html), [hardware identity](hardware-identity.html), [RINA](rina.html), and [spacetime synchronisation](spacetime-sync.html) carry the node, trust, network, and clock stories.

Those notes describe present and near-future devices. This note records that the set will change.

## What this note does not settle

The watch list of near-future devices, the review interval, and the rule for retiring a device from the foundation are still open. This note does not invent them.

## Tie-in to running examples

[Helen and Alice](helen-alice.html) currently runs on one laptop. That laptop is a present machine. A later telling may use different chips, a different network path, or a different clock. The genesis duties stay. The hardware does not have to.

[North Sea Drift](north-sea-drift.html) already depends on sensors and clocks with stated bounds. Those bounds belong to the machines of that scene. A later machine may be sharper, or differently uncertain. The duty to keep the bounds stays.
