---
id: session
title: Session
layer: node-track
prerequisites: [principal, scoped-close]
conformance_tiers: [slice]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Session

> **Concept Primer.** A session binds a principal to a node for a stretch of time. Keys stay in that principal’s vault. Exit session drops that use. Another user’s vaults stay untouched. **Session** is the CONCRETE word; other actor names are not required. Login is one identity source for that binding. It is never a claim of perfect certainty. When the identity estimate already meets the criteria of the authority in use, a separate login task is unnecessary.

Esc stands the person up and may leave the session logged in. Exit session is logout. Power off kills volatile vaults. Zeroise kills this box. Those layers are already in the Helen and Alice storyboard. This ConceptNote puts them on the December graph so a briefing can talk about login without inventing a website account. The documentation site itself has no logins.

September’s identity process on this beat is username and PIN. Success starts that user’s vault and imports the paper private key. Exit session drops that user’s vault use and the stub α / β / ω. The stub is not ML-DSA session binding. OTP still trusts `principal_id` on some paths until signed HTTP lands.

During genesis, the identity picture is thin: public keys and PINs. Over time, other mechanisms will be added. Knowledge of the PIN then becomes one of potentially many sources used together to form an identity estimate. A session may start from that login. The estimate still grades whether the seated person is the principal. The principal remains the public key. Briefing slides say logging on is one potential approach, and that it is not always necessary.

If the identity system has already identified Alice, for instance with a camera, and the certainty of that already meets the necessary criteria to use an authority, then there is no reason for Alice to conduct a separate login task. The session can bind Alice as principal from that estimate. Login remains available when the estimate is still too weak for the grant.

A session does not make identity certain. Alice might give her PIN to somebody else. The parked uncertainty draft says authorities can carry how sure the grantor wants the system to be before a grant can be used. The session is the stretch of time in which that check is live on this node.

September’s current beat still binds Alice at login, when her paper private key is imported into her vault. How a later circle uses those vault keys when a camera estimate already covers the authority, without that login import, is still open. This note does not invent that vault path.

This draft is for later review. Live `session` still binds a principal to a node and names Alice’s PIN login. The parked `identity` draft is the neighbour for the estimate. Live notes stay unchanged until the author accepts this draft.

## Tie-in to Helen and Alice

Helen runs W0 and W1 in her session. Exit session. Alice logs in with the PIN W1 printed, and imports her paper private key. While Alice sits, the node must not use Helen’s key. That is the session rule the scene exists to show.

That login is the thin genesis identity check. A later circle may add further identity sources and combine them into a graded estimate. If that estimate already identifies Alice with a camera, and the certainty already meets the criteria of the authority she needs, she can use that authority without a separate login task. The session still has to bind Alice’s public key, and the node still must not keep using Helen’s key. The current beat does not yet show the camera path.
