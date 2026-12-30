---
id: k-dag
title: K_DAG
layer: objects
prerequisites: [info-object, data-object, content-head]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# K_DAG

> **Concept Primer.** **K_DAG** is the working name for the key that locks the content of one named object. The name can be public. The bytes stay locked until a covering grant and the key both stand. A tighter wording of the same subject can have its own K_DAG, so a wider audience does not automatically receive the narrower secret.

A [DID](did.html) names an object. A [ContentHead](content-head.html) names the current commit. Those facts can sit on an open ledger. Confidentiality is a separate matter. If the bytes themselves were public, every reader of the ledger could read the object. K_DAG is the lock on those bytes.

The lock is not the [authority](authority.html). Authority says who may ask. K_DAG is what makes the stored bytes useless without the key. A person who finds a CID on IPFS still cannot read a locked object. Content-addressed storage names the bytes. It does not unlock them.

## One name, one lock

Each named object can have its own K_DAG. A document and a tighter sentence inside that document should not share one key if the two have different readers. [Nested information](nested-information.html) needs that split: a tighter reader may see more, and a wider reader must not recover the tighter key from the wider one.

The key lives in the reader’s [vault](vault.html) while it is in use. The user still does not see the raw key. Unlocking is a node act, after identity and authority have been checked.

## Where the key comes from

K_DAG can be derived from a circle master secret and the object’s name. That derivation means the circle can recover the key for a name without storing every object key in the clear. Changing only the name would rename the object. [Threshold secret sharing](threshold-secret-sharing.html) can keep that master secret from sitting whole in one place. [ML-KEM](ml-kem.html) can help wrap a recovery path for an [auditor](auditor.html): agree a fresh secret, then lock the K_DAG under a key derived from it. Those joins are still open. Whether every object uses a circle master secret, or only some objects do, is also open.

## Rotation

A K_DAG could be rotated periodically, in epochs, and on demand if required. Periodic rotation limits how long one key stays live. On-demand rotation covers a reader leaving, a suspected leak, or another named event. After rotation, new commits use the new key. Older commits may still need the older key, or they may be re-locked. That choice needs more thought. This note records the duty to rotate. It does not freeze the epoch length, the on-demand trigger, or the treatment of past commits.

[AES-256-GCM](aes-256-gcm.html) is the candidate lock for the bytes themselves. K_DAG is the key that lock uses. The two names must not be collapsed: one is the secret, the other is the method.

## What this note does not settle

The derivation formula, the epoch length, the on-demand triggers, the treatment of past commits after rotation, and the encoding of K_DAG on the circle are still open. This note does not invent them.

## Tie-in to examples

When Alice authors an information object in [Helen-Alice](helen-alice.html), the first commit lands on IPFS. The current beat does not yet show that commit locked under a K_DAG.

[North Sea Drift](north-sea-drift.html) already needs Gamma to help without exposing classified sensor resolution. A wider shared envelope can travel under one key. The sharper local fact can stay under another.
