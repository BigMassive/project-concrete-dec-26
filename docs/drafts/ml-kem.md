---
id: ml-kem
title: ML-KEM
layer: programme
prerequisites: [maths, distributed-security]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# ML-KEM

> **Concept Primer.** ML-KEM is a post-quantum method for two parties to agree a shared secret over a public path. It does not encrypt a document by itself. It produces a fresh shared secret. A key derived from that secret can then lock another key, such as a [K_DAG](k-dag.html). In CONCRETE it is a candidate way to give an [auditor](auditor.html) a recovery path into a locked object, without putting that object’s key in the clear.

**ML-KEM** is the Module-Lattice-Based Key-Encapsulation Mechanism. Encapsulation means: make a parcel that only the holder of the matching private key can open, and from that parcel both sides obtain the same secret. The public key can travel. The private key stays in a [vault](vault.html).

ML-KEM is a post-quantum method. It is meant to remain hard even if a large quantum computer appears. That matters for any wrap that must stay closed for years. Harvest-now, decrypt-later is the practical threat: someone stores today’s wrapped keys, and opens them later if the wrap was only classically hard.

## What it is for

Public-key methods are slow and awkward for large documents. Symmetric locks such as [AES-256-GCM](aes-256-gcm.html) are fast. The usual pattern is: use ML-KEM to agree a fresh shared secret, derive a wrapping key from that secret, then use the wrapping key to lock an existing object key. ML-KEM itself does not take an existing K_DAG and “put it in a parcel.” Encapsulation makes a new secret. Wrapping an existing key is a second step.

Anyone who holds the public key can make a parcel. The parcel does not, by itself, prove who sent it.

ML-KEM does not sign. Signing is a different job. In this corpus the principal’s signature path is ML-DSA-87. Key agreement and signatures must not be collapsed.

There are three common strengths: ML-KEM-512, ML-KEM-768, and ML-KEM-1024. Larger sets are slower and larger. ML-KEM-1024 is the set that matches an AES-256-class ambition. Which set CONCRETE uses is still open.

## Implications for auditors

An auditor needs to investigate insider threat and insider risk. That work sometimes requires opening a locked object. The auditor should not hold every user’s private key. A wrap under the auditor’s public key can let the auditor recover a [K_DAG](k-dag.html), or a recovery secret that leads to it, when a proper investigation requires it.

That path is powerful. It is also a concentration of power. If the auditor’s private key is stolen, every object wrapped to that key is at risk. If the wrap is missing, the auditor cannot open the object even with a lawful request. If the wrap is silent, users cannot see that an auditor path exists.

CONCRETE should be honest that an auditor could read something. The wrap, if used, then needs a published practice:

- a named auditor key, held with the same care as any other high-value key
- a recorded reason when a wrap is opened
- a split of the recovery secret, or another dual-control rule, so one person cannot open every wrap alone. Splitting an ML-KEM private key for threshold opening is not a standard off-the-shelf method. A practical split can share the recovery secret and wrap each share to a different custodian.
- several auditor groups checking each other
- a candidate rule that a judge, with a special judge-like authority, must authorise the reading
- a clear rule for what the auditor may see, and what remains need-to-know

ML-KEM can carry the wrap. It does not decide the policy. [Auditor](auditor.html) is the role. This note is the key-agreement tool that role may use.

## What this note does not settle

Whether every object carries an auditor wrap, which ML-KEM set is used, and how a wrap is rotated when an auditor leaves are still open. This note does not invent those rules.

## Tie-in to examples

[Helen-Alice](helen-alice.html) does not yet show an auditor, or a wrapped recovery key.

[North Sea Drift](north-sea-drift.html) already withholds classified sharpness. An auditor path, if added later, would still need a grant and a recorded reason. A wrap is not a right to browse.
