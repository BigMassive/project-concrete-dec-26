# Architecture charter

Project CONCRETE (December 26 Prototype) is a **documentation test** for the next CONCRETE round. It continues the programme after `sep_26_concrete`. The September tree stays separate until this approach is kept or reverted.

This charter fixes the words, the layers, and the rule that documentation and code grow together. This prototype works on the whole foundation together. Programme narrative stays on [BigMassive/CONCRETE](https://github.com/BigMassive/CONCRETE). This repository holds decision density for the December documentation approach.

## Canonical terminology

Spellings follow the September vocabulary unless this charter says otherwise. December keeps **capability** aligned with seL4, and uses **authority** for the grant one user gives another.

| Term | Meaning in this repository |
|------|----------------------------|
| **CONCRETE** | Programme name. Minimal digital foundations people and organisations can co-adopt. |
| **Node** | One computing participant. Lab runtime story from September: Elixir/OTP. Product isolation story: CHERI, seL4, and a PQC TPM. |
| **Circle of Trust** | One authority domain. One IOTA instance. An embedded circle is another instance, named by a DID. |
| **DID** | Durable name. On a configured instance: `did:iota:…`. |
| **ContentHead** | The commit CID on the DID document. Name → head lives on IOTA Identity when that package is configured. |
| **Info object** | Versioned bytes with a DID and a ContentHead. Information carries a read tree and a write tree. |
| **Data** | The same commit shape without a read tree or a write tree. Access is an authority. |
| **Principal** | The person acting. Truth is the index-0 ML-DSA-87 public key. A username is an alias. |
| **Authority** | What one user gives to another user. Held as data or information. Translated into capabilities. Nothing on the critical path without a covering authority. |
| **Capability** | seL4 token: unique unforgeable permission to access or use a specific resource in the system. Without a capability, nothing happens. |
| **Bootstrap authority** | Special authority. In essence it comes from the CONCRETE design team. Storyboard name **any**. Given to the first user on the first node. Do-anything on a fresh instance. |
| **King** | The bootstrap role. The first holder has a human name: Helen. |
| **G** | The single root information DID of the circle. |
| **Wendy-link** | An information object that cites one or two `{DID, commit CID}` ends. Not a hyperlink. |
| **Ground truth** | Durable name → head on Identity; content bytes on IPFS. OTP executes and checks. Godot stores no durable head. |
| **Godot** | Thin physical-world veneer. It calls OTP HTTP. |
| **Lab harness** | Disposable Docker Compose topology. Labelled as harness, not product architecture. |
| **RINA** | Programme networking path. The lab path is TCP/IP, labelled as harness. |

These spellings are canonical in ConceptNotes, Lean modules, and the website. September called the user grant a capability. December does not.

## Conceptual layer (working names)

The following ideas belong in CONCRETE. They are not a separate standard. The spellings below are working names for this documentation test. They may change. The concepts stay.

| Working name | Idea |
|--------------|------|
| **Space-time piece** | HQDM already says a thing is a piece of space-time. A claim names the region and interval it is about. |
| **Possibilia** | The histories still compatible with the evidence a party holds. |
| **Quantale** | An ordered combination rule so local judgements can be fused without a central editor. |
| **Scoped close** | A claim may be treated as settled only inside a declared scope: parties, extent, and authority. |
| **Recorded conflict** | Disagreement is stored. A four-valued reading (true, false, neither, both) is one way to do that. |
| **CHERI / seL4** | Product isolation story for a node. September’s lab did not run them. This prototype documents them with the rest of the node story. |
| **Session** | A short-lived binding of a principal to a node, an extent, and an authority set. |
| **ConceptNote** | December working name for one concept node in this corpus. The spelling may change. The node stays. |

Do not brand this layer as FQ2S.

## Layers

1. **Programme** — CONCRETE, ground truth, lab harness.
2. **Names and people** — DID, principal, Circle of Trust.
3. **Objects** — info object, data, ContentHead, Wendy-link.
4. **Authority** — authority, capability, and bootstrap authority.
5. **Conceptual** — space-time, possibilia, Quantale, scoped close, recorded conflict.
6. **Veneer and scene** — Godot, running examples, Helen and Alice, North Sea Drift.
7. **Node isolation, networking, and formal track** — CHERI, seL4, RINA, session, and the Lean kernel track.

A ConceptNote may depend only on ConceptNotes in the same layer or a layer listed before it. `tools/build_graph.py` rejects a missing prerequisite, a cycle, an unknown layer, and a prerequisite from a layer listed after it. `tools/build_index.py` writes the retrieval index from the same notes.

Each ConceptNote may carry a `stability` field in its YAML frontmatter. The allowed values are `musing`, `candidate`, and `core`. `musing` is a speculative, initial, or exploratory idea. `candidate` is a draft architectural proposal or an unresolved seam. `core` is a canonical or settled foundation. If `stability` is omitted, the graph builder warns and treats the note as `candidate`. An unknown value is a build failure. A `core` note must not list a `musing` note as a prerequisite. The generated graph records `stability` on each node.

When a ConceptNote is drafted, added, or revised, run the coherence pass in `docs/concept-notes/documentation.md`. Check the graph, the other ConceptNotes, the sources, and any point the sources leave open.

## Documentation corpus

- `docs/concept-notes/` holds one concept per file. Each file is a graph node. ConceptNotes do not carry reader personas.
- `docs/examples/` holds running-example specifications. The root concept is `docs/concept-notes/running-examples.md`.
- `docs/overviews/` holds short static overviews.
- `docs/concept-notes/documentation.md` documents the documentation, including reminders and secret keys.
- `docs/concept_graph.json` is generated. The synthesis engine walks it.
- `docs/concept_index.json` is generated. `docs/concept_embeddings.json` is generated when a Gemini key is available outside the repository. Unchanged ConceptNotes keep their embeddings. A first full pass may run as long as the corpus needs. The next retrieve or generator run refreshes the graph, index, embeddings, and site when a ConceptNote is added or changed.

A request is a documentation prompt, optionally with a depth and topic hints. The engine maps the prompt onto ConceptNotes, including when the prompt uses ordinary wording rather than note titles. Hybrid search finds starting notes. The walk then pulls prerequisites of those notes, notes named in their text, and a bounded set of one-hop used-by notes, in topological order, and generates Markdown. `tools/retrieve.py` runs that same walk for a reader’s own tool. When a Gemini key is available outside the repository, Gemini writes the documentation. When it is unset, the service returns a grounded offline draft.

September already has long-form docs and ADRs. December tests a stronger documentation shape: short ConceptNotes, explicit prerequisites, static pages, and a generator grounded in the same graph.

## Software and formal verification track

Placeholders live under `prototypes/`:

- `prototypes/lean4-kernel/` — Lean 4 structures for DID, ContentHead, principal, authority, and the conceptual placeholders.
- `prototypes/smt-overlap-sim/` — checks on authority coverage, name/head consistency, and space-time overlap.
- `prototypes/node-runtime/` — node runtime notes. September’s OTP runtime stays in `sep_26_concrete`.

## Runtime posture

The public site is static HTML, CSS, and vanilla JavaScript, suitable for GitHub Pages. Synthesis runs on a Python service that scales to zero. There are no user accounts, comment boxes, or feedback forms. Secret keys stay outside the repository.

## Running examples

This repository uses more than one running example. A ConceptNote may link to one example, or to several, when those scenes show the concept. Further examples may be added when the corpus has a scene for them. This charter does not invent those scenes. The root concept is [Running examples](docs/concept-notes/running-examples.md).

**Helen and Alice** is specified in [docs/examples/helen-alice.md](docs/examples/helen-alice.md). Helen founds a Circle of Trust. Alice is admitted, logs in, and authors an information object. A principal without a covering authority is refused. The default `example_scene` in ConceptNote frontmatter remains `helen-alice`.

**North Sea Drift** is the offshore measurements scene. Four parties fuse incomplete radar, buoy, weather, and positioning records after canisters fall overboard. The consulted papers call that scene Operation North Sea Drift. December uses **North Sea Drift**. A ConceptNote may use this example when the question is about bounded measurements, incomplete sensors, clock bounds, or combining records from parties that do not share one editor. The scene background currently sits in `docs/drafts/NORTH_SEA_DRIFT.md` until that background is accepted.

Helen and Alice remains the September lab beat. North Sea Drift is the measurements beat. A briefing may use either, or both, when the concept needs them.
