---
id: info-object
title: Info object
layer: objects
audiences: [architect, implementer, operator, formalist, newcomer]
prerequisites: [did]
conformance_tiers: [slice]
lean4_modules: [Concrete.Core]
example_scene: helen-alice
---

# Info object

> **Concept Primer.** An info object is versioned bytes with a durable DID and a ContentHead. The head is a ConcreteCommit: content tree, links tree, read tree, write tree, and parent. The read tree and the write tree are the access rule for information.

Information is what a person can be allowed to read or write as a named whole. The content blob matches data: bytes, and a `describes` citation that says how to interpret them. The foundation’s first commit is the exception and carries none. A ConcreteGitTree in the September slice has one branch, a blob. Read and write blobs are non-empty lists of a principal, a list DID, or the marker `everyone`.

`everyone` means every user pubkey on this circle’s D1, read live. It is not an empty list. A reader who may read the name may walk `parent_cid` and use an older content tree. The live ContentHead stays put. Putting older bytes back on the name is a new commit whose content tree is the old one.

Labels are not fields on the object. Each former label is a leaf Wendy-link whose text is that string. Discovery draws the link. A shaded edge means the citation sits behind the live head.

The vertical slice is still the right test: create a named info object, check a capability, advance the commit, and let the UI reflect backend state only.

## Tie-in to Helen and Alice

Alice authors an information object after login. The object has a DID. Its first commit lands on IPFS. The ContentHead moves. If Alice later edits the bytes, the parent is the previous commit. Helen’s **any** capability still covers a read or a write. Alice needs a covering capability of her own for the same act.
