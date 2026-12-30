---
id: ontology
title: Ontology
layer: programme
prerequisites: [concrete, maths]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Ontology

> **Concept Primer.** An ontology captures what data means. Raw numbers are not enough to share. CONCRETE uses ontologies so parties can be as precise as they need about meaning. **Ontology** is the general idea. [4D](4d.html) and [quantum ontology](quantum-ontology.html) follow from it.

Data without context can be literally meaningless. A table of temperatures still leaves open the place, the time, the units, and the instrument. An ontology is the means of recording that meaning so another party can share the data without a private pre-agreement on every heading.

CONCRETE is not itself one fixed ontology. Users create and use ontologies of their own making. CONCRETE gives those ontologies names and access control. A 4D model is one ontology a node carries. It is not the only one a user may write.

An ontology is usually written as a set of triples: subject, predicate, object. In this corpus the durable name of a resource is a DID on a Circle of Trust. Two people can mint names in their own circles without a shared registry and without those names clashing. Statements sit in information or data objects, so who may read and write can differ across one whole. A top-level ontology can be open to the circle. A sub-component can stay secret. The secret block stays consistent with the open one by using the open block’s DIDs.

An ontological reference names a set of information and data objects. Each member of the set is a citation of the commit current when the reference was written. A later advance does not rewrite that set. An authority’s meaning is such a reference.

HQDM is the 4D ontology an uninitialised node starts from. That starting choice is not a binding of every later ontology to one file. A later reference may name a newer set. An existing reference keeps the set it named.

The working names **4D** and **quantum ontology** follow from this note. 4D records meaning as extent in space and time. Quantum ontology records meaning for facts that a classical 4D trajectory does not cover. Neither replaces this general note. This note does not settle every ontology a circle may carry.

## Tie-in to running examples

Helen founding a circle mints the starting ontology names for that Circle of Trust. Alice’s information object carries a `describes` citation so the bytes can be interpreted. [North Sea Drift](north-sea-drift.html) needs shared meaning across four Circles of Trust: a radar sweep, a buoy stamp, and a canister track have to mean the same kind of thing before they can be fused. The scene already names the combined use of 4D and quantum ontologies. Gamma’s classified sensor resolution, and the wider bound Gamma may share, stay as the live scene states them.
