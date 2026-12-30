---
id: pseudonym
title: Pseudonym
layer: names
prerequisites: [principal]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Pseudonym

> **Concept Primer.** A principal may act under more than one cryptographic pseudonym. A boss grants authority to a chosen pseudonym. That split stops a person combining grants from different bosses into a power none of those bosses meant to give. Hierarchical key derivation makes those pseudonyms from one master seed, without inventing a new person.

A username is an alias. A pseudonym is a further acting identity, with its own key. The principal remains the index-0 key. Later keys are derived from the same master seed by index. Index 0 is the main identity. Index 1 and after can be pseudonyms.

## Hierarchical keys

The master seed is issued once, outside the system. HKDF derives a child seed by index. That child seed feeds key generation for the keypair at that index. Knowing a child key does not reveal the master seed. Knowing the master seed can recreate the children. Losing the master seed to a thief exposes every pseudonym derived from it. That is the hierarchical method: one root, many derived keys, each usable as a separate acting name.

[Cryptography](cryptography.html) is the lock-and-key account. This note is the identity use of that account. [Vault](vault.html) holds the derived keys for use. [Physical key custody](physical-key-custody.html) is how the person keeps a recovery copy of the root.

A hardware module can also hold attestation keys as further personas, for example for different network uses. Those are hardware pseudonyms. They are not a second human principal.

## Why bosses need the split

Alice-1 and Alice-2 can receive different grants from different bosses. If both grants sat on one key, Alice could combine them into a power neither boss meant to give. That is the confused-deputy shape on the circle. [seL4](sel4.html) names the kernel side. Pseudonyms are the organisational side.

A grant to a pseudonym must not silently become a grant to every other pseudonym of the same person.

## What this note does not settle

How a pseudonym is named on a circle, how discovery shows it, and how many indices a person may hold are still open. This note does not invent that encoding.

## Tie-in to running examples

Alice logs in as herself in the current [Helen-Alice](helen-alice.html) beat. The scene does not yet show Alice acting under a second pseudonym. The rule still matters: a grant to Alice for one task must not silently combine with another boss’s grant for a different task.
