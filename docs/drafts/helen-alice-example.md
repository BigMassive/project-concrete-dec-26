# Helen and Alice

Helen and Alice are one running example. The scene is the September Circle of Trust beat, retold here so a briefing can walk it without opening `sep_26_concrete`. Other running examples are named in the [Running examples](../concept-notes/running-examples.md) ConceptNote. A ConceptNote may link to this example, and to others, when those scenes show the concept.

One laptop is node-1. Helen is the first user. King is her role, not her username. She holds the bootstrap authority **any**.

## Genesis

Helen powers the node, founds a Circle of Trust, and the node writes G, the single root information DID. D1 holds member public keys. D2 holds node endorsement keys. D3 holds `{public_key, username}`. The foundation and HQDM objects are minted as the circle starts. Godot shows the room and the node console. Durable writes go through OTP HTTP to IPFS and IOTA Identity.

A second fill of the shared `cot_root` object fails. Zeroise clears this box. It does not delete the circle on the chain.

## Alice arrives

Helen admits Alice. Alice’s public key is a principal. Her username is an alias. She logs in with the console secret. Login is not genesis. After login she can discover names the circle allows her to see.

Alice authors an information object: a DID, a first commit on IPFS, and a ContentHead move on the Identity document. She may attach a Wendy-link. The link cites `{DID, commit CID}` so the version she attached stays named after the head moves on.

## The authority question

*May Alice advance Helen’s information object?*

- If Alice holds no covering authority, OTP fails closed. Godot shows the backend denial.
- Helen’s **any** authority covers the mutate.
- A GraphEdit lock flag is not the access control.
- The UI does not invent a successful local head.

## What this scene is for

A newcomer can follow Helen and Alice without the ADR set. An architect can see ground truth: Identity for the head, IPFS for bytes, OTP for the check, Godot as veneer. An implementer can see which facts September already built and which this prototype documents with the rest of the foundation.

Helen and Alice remains the default `example_scene` in ConceptNote frontmatter, and the September lab beat.

## Tie-in to running examples

Helen and Alice is itself a running example.  Other concepts notes can point to it to highlight an implementation opportunity and/or provide a user with a practical example and/or point the user to a (downstream) live example of that concept in a running system.
