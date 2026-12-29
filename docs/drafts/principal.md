---
id: principal
title: Principal
layer: names
prerequisites: [concrete]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
stability: candidate
---

# Principal

> **Concept Primer.** A principal is the person acting on a node. The truth of that person is the index-0 ML-DSA-87 public key, encoded `mldsa87:…`. A username is an alias. A PIN is a console secret, not the principal. Knowledge of that PIN can still be one source in an identity estimate of whether the seated person is that principal. The estimate is never a claim of perfect certainty.

CONCRETE separates the human name, the login alias, and the cryptographic person. Helen is a human name. King is a role. The principal that holds **any** is Helen’s public key. Alice’s username may appear on D3. The authority check still keys off the public key.

The master seed is issued once, outside the system. HKDF derives keypairs by index. Index 0 is the main identity. In the product story the vault is volatile and later sits on seL4. In the September lab the vault is a simple Elixir process, labelled as a stand-in. Use-not-see is the product rule. Paper and genesis fields may show keys as a labelled exception.

OTP still trusts `principal_id` on some September paths until signed HTTP lands. Briefings must say so. A pretty login screen is not ML-DSA session binding.

D1 membership is not a substitute for the key. The username does not belong in the authority record as the holder. The public key is encoded the same way everywhere.

During genesis, the identity picture is thin. The parked identity draft says the only data the identity system then has are public keys and PINs. September genesis also writes usernames on D3, paper private keys into the vault, and the node endorsement key on D2. Those extra genesis facts stay September lab facts. Over time, other mechanisms will be added to provide a richer picture. At that point, knowledge of the PIN becomes one of potentially many sources of identity, used together to form an identity estimate. The principal remains the public key. The estimate grades the evidence that the seated person is that principal. It does not replace the key.

If that estimate already identifies Alice, for instance with a camera, and the certainty already meets the necessary criteria to use an authority, Alice need not conduct a separate login task. The principal is still her public key. Login is one way to support the estimate. It is not a second identity of its own.

This draft is for later review. Live `principal` still says a PIN is a console secret, not the principal. That sentence stays. The parked `identity` draft is the neighbour for the estimate. Live notes stay unchanged until the author accepts this draft.

## Tie-in to Helen and Alice

Helen’s paper carries her key. Alice’s public slip is given to seated Helen so Alice can be admitted. W1 also prints a PIN. After Exit session, Alice logs in as herself, with that console secret and her paper private key. The node must not keep using Helen’s key while Alice sits. That is a principal rule, not a costume change in Godot. The current beat can check the PIN. It does not yet combine later identity sources into a graded estimate. Alice might still give her PIN to somebody else. The system can never be 100% sure of any user’s identity.

If a later circle already identifies Alice with a camera, and that certainty already meets the criteria of the authority she needs, she can act as that principal without a separate login task. The node must still use Alice’s key, not Helen’s.
