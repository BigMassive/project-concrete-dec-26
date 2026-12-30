---
id: vault
title: Vault
layer: node-track
prerequisites: [session, principal, sel4]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Vault

> **Concept Primer.** A vault is the place on a node where a person’s keys are held for use, and kept from being seen. Users should not handle raw keys day to day. The vault uses a key. It does not display it. **Vault** and **keystore** name the same duty: keep secrets usable, and keep them unseen.

A [principal](principal.html) is a cryptographic person. That person is useless if the private key sits in a chat log, a screenshot, or a shared folder. The vault is the local holder of those keys while a [session](session.html) is live. Exit session drops that use. Another user’s vaults stay untouched. Power off clears volatile vaults.

The product vault sits on [seL4](sel4.html). Isolation keeps one subject from reading another subject’s keys. [Trusted hardware](trusted-hardware.html) and a PQC TPM sit under that story: a vault on a machine that has been opened or swapped is not a vault. [Zeroise](zeroise.html) clears local secrets. Whether that also ends the hardware’s life is still open.

## Use, not see

Use-not-see is the product rule. The node may sign, decrypt, or unlock with a key. The person should not be shown the raw number. Paper and genesis fields may show keys as a labelled exception, because founding a circle still needs a way to hand a public slip to the person who admits a new user. That exception is not the daily path.

A pretty login screen is not a vault. A PIN is a console secret, not the principal. The vault holds the keys that prove the principal. Identity evidence, including a camera or a dongle, grades confidence that the seated person controls those keys. It does not replace the vault.

## What the vault holds

The vault holds the person’s signing keys, and later the keys that unlock [K_DAG](k-dag.html) material for named objects. It may hold a spare derived key for a [pseudonym](pseudonym.html). It does not hold the Circle of Trust. Circle facts live on Identity and IPFS. The vault is this box.

Keys in the vault are for work on this node, including disconnected work. An offline vault still follows use-not-see. A boss or an auditor may later be allowed to expunge keys from a vault. Expunge is not a right to read the keys. That oversight path is still open.

## What this note does not settle

The vault’s unlock ceremony, the spare-key set, the offline lifetime, and the expunge grant are still open. The current lab vault is a labelled stand-in. This note does not invent the product encoding.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Alice logs in and the node must use Alice’s key, not Helen’s. That is a vault and session rule. The beat still runs on the lab stand-in. It does not yet show a seL4 vault, or a boss expunging a key without reading it.

[North Sea Drift](north-sea-drift.html) already needs parties to withhold some secrets while still cooperating. A vault is one place those secrets stay local.
