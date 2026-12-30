---
id: cryptography
title: Cryptography
layer: programme
prerequisites: [maths, distributed-security]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Cryptography

> **Concept Primer.** Cryptography is the use of mathematical locks and keys. In CONCRETE it identifies people and machines, locks data and information, and binds grants to unforgeable tokens. Post-quantum cryptography, **PQC**, is the family of those techniques meant to remain hard even if a large quantum computer appears. Keys do much of the security work. They are not the whole model.

[Maths](maths.html) already asks for proven capabilities, including the duty to keep secrets secret. [Distributed security](distributed-security.html) already says cryptographic keys do much of the work, and that they sit beside physical measures, identity evidence, network isolation, and local grants. This note is the cryptography account behind those sentences.

A lock without a key is noise. A key without a trustworthy machine is a secret sitting on untrusted hardware. Cryptography therefore links, among other places, to [trusted hardware](trusted-hardware.html) and [seL4](sel4.html). Those notes carry the machine story. This note carries the mathematical one.

## What CONCRETE already uses keys for

A [principal](principal.html) is the cryptographic person. The truth of that person is the index-0 ML-DSA-87 public key. A username is an alias. A PIN is a console secret, not the principal. The master seed is issued once, outside the system. HKDF derives keypairs by index. Use-not-see is the product rule: users should not handle the raw key day to day.

[Distributed identity](distributed-identity.html) does not replace that key. It grades the evidence that the seated person controls it. A [session](session.html) keeps keys in that principal’s vault. Exit session drops that use.

A [DID](did.html) is a durable name. A [ContentHead](content-head.html) moves when a commit becomes current. An IPFS CID is a fingerprint of a block, calculated from the bytes. Those names and fingerprints are cryptographic facts. They are not a substitute for a covering [authority](authority.html).

Information and data can be cryptographically locked. Identity and authority decide whether access is granted. Given the go-ahead, a key decrypts the data. Most of that work stays under the hood. The ledger that holds names can stay open. Confidentiality is a separate matter of keys and grants.

An authority is the grant one user gives another. A [capability](capability.html) is the seL4 token the machine honours. Cryptographic tokens can carry a grant across a circle. They are not automatically either of those two things. The translation belongs with the access story.

## Post-quantum cryptography

ML-DSA-87 is a post-quantum signature scheme. The product isolation story for a node is [CHERI](cheri.html), [seL4](sel4.html), and a PQC TPM. A TPM that still used only pre-quantum algorithms would leave the hardware root behind the rest of the key story.

Harvest-now, decrypt-later is the practical reason PQC belongs in the foundation for locks and key agreement. Ciphertext stored today may still be sensitive when a later machine can break yesterday’s public-key wraps. Signatures are a different long-life problem: a future machine might forge a new signature under an old key. A signature already checked and stored is not rewritten by that later attack. Long-lived identity keys still need a migration path. CONCRETE therefore treats PQC as part of the present key story, not as a later patch.

Quantum computing as hardware, a quantum ontology, and post-quantum cryptography are three different facts. They must not be collapsed.

The current lab does not run a PQC TPM. The lab vault is a labelled stand-in. A pretty login screen is not ML-DSA session binding.

## Trusted hardware and seL4

Keys have to live somewhere physical. People lose them. A vault on a machine that has been opened, swapped, or quietly altered is not a vault. [Trusted hardware](trusted-hardware.html) asks whether the machine is what it claims, whether it has been tampered with, and whether it does what is expected. A PQC TPM is part of that hardware root.

[seL4](sel4.html) isolates subjects. A decoder fault, or a confused deputy, should not become use of another principal’s keys. The product vault sits on seL4. Isolation does not invent the cryptography. It keeps one subject from using another subject’s keys.

[Hardware identity](hardware-identity.html) names the box, including the TPM. Cryptography without that name cannot say whose machine held the key.

## Different countries, different stances

Countries do not share one cryptographic stance. Some adopt internationally published algorithm suites and publish migration plans toward PQC. Some keep national algorithm families and run their own post-quantum work beside them. Some require approved algorithms for government or critical systems. Some restrict civilian use of strong cryptography, or require exceptional access to keys. Some treat strong cryptography as ordinary infrastructure. Some treat it as a controlled export.

Those differences matter for a foundation that more than one country may adopt. A Circle of Trust in one country may be required to use one suite. A circle in another country may be required to use another. International cooperation then needs a tools answer: how names, grants, and locked records cross a boundary without pretending that every state has chosen the same algorithms or the same lawful-access rules.

CONCRETE does not mandate itself on any population. National cryptographic law stays with the country. This note does not write that law. It records that the stances differ, and that a shared foundation has to live with that difference.

The present December spellings are ML-DSA-87 for the principal and a PQC TPM in the product node story. Those spellings are this prototype’s facts. They are not a claim that every country will adopt them.

Further notes carry the key story in more detail: [Vault](vault.html), [K_DAG](k-dag.html), [AES-256-GCM](aes-256-gcm.html), [ML-KEM](ml-kem.html), [Pseudonym](pseudonym.html), [Physical key custody](physical-key-custody.html), [Threshold secret sharing](threshold-secret-sharing.html), and [Auditor](auditor.html).

## What this note does not settle

The product choice of cipher, the key-rotation rule, and the join between two national algorithm suites are still open. Homomorphic encryption, as a specialist and costly option, is also open. This note does not invent those mechanisms.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Helen’s paper carries her key. Alice’s public slip is given so Alice can be admitted. The authority check keys off the public key. The beat still runs on the lab vault. It does not yet show a PQC TPM, or a product seL4 vault.

[North Sea Drift](north-sea-drift.html) already needs parties to share some records and withhold others. Cryptographic locks are one way to keep a secret while still cooperating. The scene does not yet walk those locks.

[Running examples](running-examples.html) already names United Kingdom adoption as one country’s path. A national take-up of CONCRETE would have to sit beside that country’s cryptographic stance, including its PQC migration, without treating that stance as the world’s stance.
