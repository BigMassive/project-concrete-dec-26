---
id: bootstrap-authority
title: Bootstrap authority
layer: authority
prerequisites: [authority]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Bootstrap authority

> **Concept Primer.** The bootstrap authority is a special authority. In essence it comes from the CONCRETE design team. It is given to the first user on the first node of a fresh instance. It authorises anything anywhere. The storyboard name is **any**. The first holder is Helen, in the role of King.

A fresh circle needs a first authority or genesis cannot write G, D1, or the first grants. **any** is that authority. It is a live check on mutates. It is not a Godot flag and not a supervisor bypass. The lab supervisor never holds it.

September called this grant the bootstrap capability, and ADR 0005 recorded the auto-mint to the first user on the first node. December keeps that operational rule and renames the grant: it is a bootstrap authority, not a capability. The sources do not use the phrase “CONCRETE design team”. That origin is the December wording for this special first authority.

King is the role. Helen is the human name of the first holder. She can run W1 because she holds **any**, not because W1 is unlocked. After Alice is admitted, Alice does not inherit **any**. Further grants are ordinary authorities.

ADR 0005 left a meaning URI off this grant. December documents the operational rule: first user, first node, do-anything, fail closed for everyone else. The ontological account of the grant sits with the rest of the authority story.

Zeroise clears this box and may offer King-making again. When Identity is configured, King-making still fails while the chain root holds a G. A blank circle is a new instance.

The previous December id was `bootstrap-capability`.

## Tie-in to running examples

Helen’s key paper and W0 found the circle. W1 is Helen’s bootstrap work. Alice, after login, can do the work her grants cover. If a second user tries Helen’s mutate and succeeds, the bootstrap rule has been broken, whatever the console shows.
