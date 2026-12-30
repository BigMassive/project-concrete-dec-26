---
id: search-and-discovery
title: Search and discovery
layer: objects
prerequisites: [wendy-link, circle-of-trust]
conformance_tiers: [slice]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Search and discovery

> **Concept Primer.** Discovery is how a principal finds names the circle allows them to see. The walk starts from G and follows [Wendy-links](wendy-link.html). Search is the wider finding of data and information. A person does not see what they are not allowed to see. The finding has to be understandable. That is an [HMI](hmi.html) duty as well as a graph duty.

After login, a person needs to find work. There is no ordinary filesystem as the product story. Wendy-links, search, and discovery form the web of the circle. An object written at genesis but never linked from G will not be found by the walk from G. D5 cites a person’s discovery root.

Discovery is gated by [authority](authority.html). A local list in the veneer is not the circle index. Across circles, the main loss is global search of another circle. A name from another circle can still be held. Reading a closed object on that circle is a separate grant.

## Wendy-links as the path

A Wendy-link is a first-class citation, not a hyperlink buried in a page. Discovery draws the link. A shaded edge means the citation sits behind the live head. Walking those links is how a restart finds D1–D5, workspaces, and other circle objects.

Search may later use content, meaning, and IPLD structure. Whether a full search engine is foundational is still open. Discovery from G is already a circle duty.

## HMI

Finding is a human act. If every tool invents its own way to search, people cannot carry a working habit from one tool to the next. [HMI](hmi.html) asks for coherence among families of interface components. Search and discovery need that coherence: the same idea of a name, a link, a shaded older citation, and a refused read.

A person should be able to understand a missing result, without being told that a hidden object exists. For a catalogue of data, the circle may allow a person to know that a dataset exists even when they may not read it. For tight need-to-know information, “not granted” can itself leak the name. The HMI has to respect that difference. The exact rule is still open.

## What this note does not settle

The search engine, the ranking, and the cross-circle discovery rule are still open. This note does not invent them.

## Tie-in to examples

After login, Alice discovers names in [Helen-Alice](helen-alice.html). If her public key or person DID is stored and never linked from G, a restart walk will not load her, and login will not find the key. That is a discovery duty. Godot’s local list is not the circle index.
