---
id: physical-key-custody
title: Physical key custody
layer: names
prerequisites: [principal]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Physical key custody

> **Concept Primer.** An individual’s keys will probably need a physical copy, kept somewhere safer than a laptop: a bank box, a home safe, or several such places. The working copy lives in a [vault](vault.html). The recovery copy lives offline. One complete copy in one place is a single point of failure.

The master seed is issued once, outside the system. From that seed, hierarchical derivation makes the person’s keys. If the seed is lost and no copy remains, the person may be locked out of their own cryptographic life. If the seed is copied by the wrong person, that person can act as them.

So people will seek a physical copy. Paper, metal plate, or a hardware token can all serve. The copy should survive fire, flood, and a lost laptop. It should not sit in a photograph on a phone.

## Why a bank, and why more than one place

A bank safe-deposit box is a familiar strong place. It is not a perfect place. Access follows bank hours. A lawful order can open a box. A dishonest insider is a real, if uncommon, risk. A single complete seed in one box can be stolen or seized as a whole.

Splitting the secret across several banks, or across a bank and other safe places, reduces that single point. [Threshold secret sharing](threshold-secret-sharing.html) is one way to split: no one box holds a usable whole. A simpler split of a written seed is weaker, because a partial phrase can still leak structure. The split method matters.

No one bank, or one place, should hold enough shares to rebuild the secret. Different banks, and preferably different places, keep one incident from opening everything.

## What not to do

Do not store the only copy in the same bag as the laptop.

Do not photograph the seed and leave the photograph in ordinary cloud storage.

Do not treat a bank box as a substitute for the vault. Daily work uses the vault. The box is for recovery.

Do not leave recovery to memory. People forget. Metal and paper last longer than recollection.

## Recovery, death, and help

A person may need a trusted helper, an executor, or a later self to recover. That plan has to be written down without writing the secret itself into an ordinary will that many people will read. Legal access to a box is part of custody. This note does not write that law.

## What this note does not settle

The recommended split, the media, the check interval, and the helper rule are still open. This note records the duty: individuals will seek physical custody, and one complete copy in one place is not enough.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Helen’s paper carries her key, and Alice’s public slip is handed over for admission. That paper is a labelled genesis exception. It is not yet a full physical-custody plan.

A later telling can add the bank box, the second place, and the recovery of a lost laptop without inventing a new principal.
