---
id: principal
title: Principal
layer: names
audiences: [newcomer, architect, security, implementer, operator]
prerequisites: [concrete]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Principal

> **Concept Primer.** A principal is the person acting on a node. The truth of that person is the index-0 ML-DSA-87 public key, encoded `mldsa87:…`. A username is an alias. A PIN is a console secret, not the principal.

CONCRETE separates the human name, the login alias, and the cryptographic person. Helen is a human name. King is a role. The principal that holds **any** is Helen’s public key. Alice’s username may appear on D3. The capability check still keys off the public key.

The master seed is issued once, outside the system. HKDF derives keypairs by index. Index 0 is the main identity. In the product story the vault is volatile and later sits on seL4. In the September lab the vault is a simple Elixir process, labelled as a stand-in. Use-not-see is the product rule. Paper and genesis fields may show keys as a labelled exception.

OTP still trusts `principal_id` on some September paths until signed HTTP lands. Briefings must say so. A pretty login screen is not ML-DSA session binding.

Security readers should not treat D1 membership as a substitute for the key. Architects should not put the username in the capability record as the holder. Implementers should encode the public key the same way everywhere.

## Tie-in to Helen and Alice

Helen’s paper carries her key. Alice’s public slip is given to seated Helen so Alice can be admitted. After Exit session, Alice logs in as herself. The node must not keep using Helen’s key while Alice sits. That is a principal rule, not a costume change in Godot.
