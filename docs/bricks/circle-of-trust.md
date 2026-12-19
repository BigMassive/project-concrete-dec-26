---
id: circle-of-trust
title: Circle of Trust
layer: names
audiences: [architect, operator, security, newcomer, implementer]
prerequisites: [did, principal]
conformance_tiers: [slice]
lean4_modules: []
example_scene: helen-alice
---

# Circle of Trust

> **Concept Primer.** A Circle of Trust is one organisation or authority domain that runs one IOTA instance. Many circles are many instances. An embedded circle is another instance, named from the outer one by a DID. It is not several roots on one chain, and it is not generic PKI “circle of trust” prose.

G is the single root information DID of the circle. Its Identity object id is the one field of a shared `cot_root` object on that instance. A second fill fails. Other names on that instance are not further circles. D1–D5 and workspace titles are found by walking Wendy-links from G.

D1 is membership of people: user public keys. D2 is boxes: node endorsement keys. D3 is pubkey to username. D4 is pubkey to PIN, a lab exception with a tight read cap. D5 cites a person’s discovery root. The public key lives on one PublicKey sign of the person. Display names are their own signs.

At genesis, node-1 writes its own endorsement key into D2. A later box joining an existing circle must not auto-write the remote G’s D2. A blank circle is a new instance. Zeroise kills this box. The chain copy of the circle remains.

Architects should keep “one instance, one circle” as a hard sentence. Operators should not treat a second laptop as a second G on the same chain. Security readers should treat D2 as node admission, distinct from D1 person admission.

## Tie-in to Helen and Alice

Helen founds the circle on node-1. Alice is admitted as a person on D1, not as a second root. When Alice discovers names, the walk starts from G. If genesis is replayed after G exists, it fails. That failure is the circle protecting its single root.
