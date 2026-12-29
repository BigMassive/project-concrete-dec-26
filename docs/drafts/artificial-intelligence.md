---
id: artificial-intelligence
title: Artificial Intelligence
layer: programme
prerequisites: [concrete, computing-pre-history, maths, uncertainty]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Artificial Intelligence

> **Concept Primer.** Artificial Intelligence is a family of tools that work from data and then classify, predict, generate, or recommend. In CONCRETE those tools sit on the foundation. CONCRETE supports modern AI by making data, meaning, provenance, authority, and uncertainty shareable. Ground truth, a grant, and a person’s judgement stay with the foundation and the people who use it.

**Artificial Intelligence** is the public name used here. The live corpus names AI and does not yet define it. This draft uses the ordinary sense: software that finds patterns in data and then acts on new inputs. That includes modern machine learning and generative models. The spelling of a shorter name may change. AI is a tool people may use. CONCRETE is the socio-technical foundation those tools can sit on.

[CONCRETE](concrete.html) is a programme for minimal digital foundations: security, data, information, computation, and resource management. The programme site says that on a day-to-day basis users will work with tools built on those foundations. Wherever there is choice, that choice is left to the toolmakers.

## What it is

[Computing pre-history](computing-pre-history.html) already says computing rests on maths, physics, and engineering choices. A stored-program machine can run any procedure that can be written down. Specialised hardware such as GPUs already sits beside that everyday picture. AI is one later family of procedures that such machines can run.

Briefing slides list AI among the technical developments of the last sixty years, beside maths, cryptography, networking, and quantum work. The same slides say new powerful techniques such as AI rely on data, and that today’s siloed estate leaves that data unavailable.

The programme site names AI among technologies whose specialist proponents can correctly claim wider benefits. From a CONCRETE perspective there is no need to take sides. The aim is to enable such techniques together, and to seek the largest benefits.

[Maths](maths.html) already says best-effort engineering is no longer good enough. Proven capabilities are needed to defend against attack, keep secrets, and keep AI algorithms in check. Algorithms, data, and computations can be risk-to-life operations.

[Uncertainty](uncertainty.html) already says no measurement nor model of the world is exact. An AI model is a model of that kind. Its output still needs the uncertainty the evidence carries.

The socio-technical draft in this repository names the Alignment Problem as the difference between what people think a tool might do and what it actually does, and notes that the term is commonly used in discussions about Artificial Intelligence. That draft now points at this concept.

## Potential role in CONCRETE

The foundation page says users work with tools, and that the foundation enables those tools by providing a single standardised approach to security, data, and resource management. AI can be one such tool family. A person may use it to search, summarise, translate, detect, plan, or draft. A circle may use it to analyse data that a person should not have to read raw.

[Boss-based access control](bbac-governance.html) already says most people, most of the time, do not read raw data. They use a tool that turns data into something a person can see or hear. An AI tool can be that kind of tool. Raw-data access still matters when someone is making the tool or doing analysis. The grant for that data remains an authority from a boss to a user.

The potential role is therefore assistive and analytical. A circle may run AI tools on data and information it is allowed to use. The live notes do not make such a tool King, a principal, or the covering authority. Whether a later design would give a tool any of those roles is an open point.

This December documentation test already uses AI tools as readers of the ConceptNote graph. The generator may ask Gemini to write. That is a fact about how this corpus is briefed. CONCRETE’s product architecture remains the foundation those notes describe.

The programme site also says lots of software will exist largely independently of the underlying CONCRETE foundations. IOTA smart contracts are algorithms in that environment. Oracles are named as non-foundational software. Those lines are about algorithms and automations. They are not an AI design.

## Where it is likely to be found

AI is likely to be found in tools: analysis, search support, drafting, translation, detection, and other work that turns data into something a person can use. Once data can be shared with meaning, those techniques have something to work on. Briefing slides already name that data gap.

It is also likely to be found where a person wants help with volume: many records, many parties, many possible readings. North Sea Drift is a measurements scene of incomplete records. The live notes leave that scene as a fusion of bounded measurements. They do not yet put an AI model into it.

Indicative development activities on the programme site already expect data-related algorithms, a library of obfuscation and synthetic-data algorithms, and standards for statistics, uncertainty, and probability. Those activities are not named as AI. Data-related algorithms for storage, naming, search, discovery, and updates are named as a core part of the foundation. End-users are not expected to work directly with those foundation algorithms. The distinction matters: some algorithms belong to the foundation; AI, as the sources currently name it, belongs with the techniques the foundation is meant to enable.

Search and discovery on the site is still marked as cutting-edge. The page says it is not clear whether search engines are foundational. An AI search tool would sit in that same unsettled place until the sources say otherwise.

## Where it is not

The live notes already place several facts outside any tool.

[Ground truth](ground-truth.html) is the ContentHead on Identity and the bytes on IPFS. A model’s output is a further reading of evidence. It is a different fact from that head.

A [DID](did.html) is a durable name. A [ContentHead](content-head.html) is the live commit. A [Wendy-link](wendy-link.html) cites a name and the commit that was current then. An AI summary of an object would still need those names if a later reader is to know what was summarised.

An [authority](authority.html) is the grant one user gives another. A [capability](capability.html) is the seL4 token. Nothing on the critical path proceeds without a covering authority. A fluent answer is a different kind of thing from that grant.

The 4D ontological approach is the programme’s account of meaning. The site says that without it, data such as the number 4 can be literally meaningless. An ontology captures and shares meaning. A model that predicts a label has published a prediction. The sources do not treat that prediction as the ontology.

September’s mock stores names, heads, citations, and a fail-closed authority check. It does not implement a CONCRETE AI service. Godot AI in that tree is an editor connection used to drive the open Godot editor. It is a development aid. The [Godot veneer](godot-veneer.html) remains the thin physical-world view.

CONCRETE is offered as an option. People and organisations may adopt the foundations at their own pace. The sources do not require a circle to run AI tools.

## How CONCRETE supports modern AI

Modern AI needs data it is allowed to use, a shared account of what that data means, a record of where the data came from, and a way to keep the tool in check. Briefing slides say today’s siloes leave the data unavailable.

CONCRETE supports that work through the foundation it already describes:

- **Data and information.** Named commits, ContentHeads, and the split between data and information give a tool something durable to read, under an authority or a reader list.
- **Meaning.** The 4D ontological approach is there so shared data can carry shared meaning. The site calls ontologies the ultimate tool for data interoperability and for clarity of meaning.
- **Provenance.** Briefing slides say data is provenance-tracked so the mesh can say where it came from and what later used it. The provenance page says people need to track forwards and backwards when an assumption is later questioned. That is the support a later reader needs if they are to know what a tool used.
- **Authority and least data.** BBAC seeks the dataset with the least potential information content that can still do the task. A tool that needs data still needs that grant. Obfuscation and synthetic-data algorithms are named on the development-activities page as support for that least-data rule.
- **Uncertainty.** A model output that dropped its bounds would look sharper than the evidence. CONCRETE already treats uncertainty as a first-class citizen.
- **Accountability.** Maths asks that AI algorithms be kept in check. Provenance, authority, and recorded conflict are foundation facts a later check can use. They do not themselves prove a model.

The implications page asks where the algorithms are, and sketches a move from companies to users, with help from some friends. A social-media note on the briefing slides says a person can own the algorithm. Those lines are about who runs a tool. They are a sketch, and they are not a finished AI architecture.

IPFS notes already say a person or process may co-locate a large amount of data at a node in order to run a particular algorithm. That is a placement fact. The site does not name the algorithm as AI.

## What September and December already built

September stores named objects, heads, citations, and a fail-closed check. December documents that beat, and documents maths, uncertainty, and the documentation graph. None of those notes is an AI ConceptNote. This draft leaves models, training pipelines, and any rule that an AI output may advance a ContentHead to later sources.

The consulted papers for this corpus discuss 4D trajectories, drifting buoys, and probabilistic ocean models. They do not discuss Artificial Intelligence.

## Open points

The sources do not define Artificial Intelligence, and they do not name which AI techniques CONCRETE will host.

They do not settle whether an AI tool may hold a principal, a session, or an authority of its own.

They do not settle how an AI output is stored: as data, as information, or as some other object.

They do not settle how provenance records that a named commit was used to train or to prompt a model.

They do not settle the Alignment Problem beyond the socio-technical draft’s sentence that the term is used in AI discussions.

They do not say how “keep AI algorithms in check” is done, beyond the maths note’s call for proven capabilities.

They do not say whether search, including AI-assisted search, is foundational.

## Tie-in to Helen and Alice

Alice authors an information object. Helen can resolve that name. An AI tool that later summarised Alice’s object would still need a covering authority or a reader-list right, and it would still need the commit CID if the summary is to stay tied to the version it used.

If Alice is refused a mutate, the denial is the missing authority. An AI explanation of that denial would still leave OTP’s check as the fact that matters. The Helen and Alice beat stays a lab check of names, heads, and grants. It does not yet show an AI tool in the circle.
