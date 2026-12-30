---
id: aes-256-gcm
title: AES-256-GCM
layer: programme
prerequisites: [maths, distributed-security]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# AES-256-GCM

> **Concept Primer.** AES-256-GCM is a widely used way to lock bytes and to detect tampering with those bytes. AES-256 is the lock. GCM is the method that both hides the content and seals it, so a changed ciphertext fails the check. In CONCRETE it is a candidate lock for data and information under a [K_DAG](k-dag.html).

Most people never need to see this machinery. They need to know what it promises, and what it does not promise.

## What the two names mean

**AES** is the Advanced Encryption Standard. It is a public, well-studied method for turning readable bytes into unreadable bytes, and back again, when you hold the key. **256** is the length of that key in bits. A longer key is not a magic shield. It is a larger space of possible keys, so guessing becomes impractical.

**GCM** is Galois/Counter Mode. It does two jobs at once. It encrypts the bytes, and it produces a short tag that says “these bytes, and this extra public label, have not been altered.” That combination is called authenticated encryption. A lock that only hides, and does not seal, can let an attacker flip bits and hope the result still looks plausible. GCM is meant to refuse that.

The extra public label is called associated data. It can name the object, the previous commit, or the reader list, without putting those facts inside the secret. It cannot name the CID of the ciphertext it is sealing, because that CID is calculated from the sealed bytes. If someone changes the label, the tag fails.

## What a person can picture

Think of a locked box with a numbered seal. The key opens the box. The seal tells you whether anyone has pried at the lid. AES-256-GCM is that box and that seal together. The ciphertext is the locked box. The tag is the seal. The nonce, explained below, is the unique number stamped on this sealing.

If the tag does not match, the honest response is to refuse the bytes. A node that decrypts first and checks later has already shown the contents.

## The nonce: the rule that must not be broken

GCM needs a nonce: a number used once with a given key. The nonce is not secret. It can travel with the ciphertext. It must not repeat under the same key.

If the same key and the same nonce are used twice, two bad things happen. First, the two ciphertexts can be combined to reveal how the two plaintexts differ, and often to recover them. Second, the secret used to make the seal can be recovered, after which an attacker can forge tags. One reuse is enough. Nothing looks broken at the moment of reuse. Encryption still “works.” The damage is silent.

So a CONCRETE store that uses AES-256-GCM has to guarantee that each encryption under one K_DAG uses a fresh nonce. A counter is one way. A carefully limited random nonce is another. Restarts, backups, cloned disks, and two nodes encrypting under the same key all have to be part of that guarantee. The exact nonce rule is still open. The duty is not.

## What AES-256-GCM does not do

It does not decide who may ask for the key. That is [authority](authority.html) and need-to-know.

It does not hide the length of the content perfectly. A longer document still makes a longer ciphertext.

It does not replace [cryptography](cryptography.html) as a whole. Signatures, names, and key agreement are other jobs. AES-256-GCM locks and seals bytes. [ML-KEM](ml-kem.html) can help two parties agree a key. ML-DSA-87 signs. Those must not be collapsed.

It is not post-quantum in the public-key sense. AES-256 is widely treated as still strong against known quantum attacks on the cipher itself. The public-key methods that wrap or sign are the ones that need a post-quantum path. Harvest-now, decrypt-later is mainly a threat to those public-key wraps, not a reason to treat AES-256 as already broken.

It does not make a weak key strong. A K_DAG that is guessable, reused across unrelated objects, or left in a log, defeats the cipher.

## Why CONCRETE would use it

Data and information sit on content-addressed storage. The name of a block can be public. The bytes need not be. AES-256-GCM is a candidate because it is standard, fast, and seals as well as hides. A reader who is allowed to open an object can check the tag before trusting the bytes.

Plain AES-256-GCM must not reuse a nonce in order to make two copies share a CID. Reuse is the failure this note already named. A mode built for nonce-misuse resistance, such as AES-GCM-SIV, is a different tool. Whether CONCRETE wants deterministic ciphertext is still open. A fresh nonce makes two encryptions of the same bytes look different, which can help privacy and can make caching harder.

The tag proves that someone holding the key made the ciphertext. It does not prove which person that was. Authorship still needs a signature.

## What this note does not settle

The nonce construction, the associated-data fields, the tag length, and whether every object uses this cipher are still open. This note names a candidate. It does not freeze the product encoding.

## Tie-in to examples

Alice’s information object in [Helen-Alice](helen-alice.html) currently lands as lab bytes. The beat does not yet show an AES-256-GCM lock, a tag check, or a refused open.

[North Sea Drift](north-sea-drift.html) already shares some records and withholds others. A sealed ciphertext can travel. The key stays with the parties who may open it.
