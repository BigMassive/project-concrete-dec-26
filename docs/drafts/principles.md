---
id: principles
title: Principles
layer: programme
prerequisites: [concrete]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Principles

> **Concept Primer.** CONCRETE is built on a small number of simple principles that people can understand, including children. Those principles keep the system understandable and predictable. The four basic user needs are a starting point for that design. They limit the technical design space. The stack and its later configuration then have to stay inside that space.

**Principles** is the name used here. The programme site says CONCRETE needs to be based on a small number of easy-to-understand principles, easy for all humans, and not only for specialists. Briefing slides say the same thing in plainer words: it must be understandable and predictable for all users, including children. That is more than a simple-looking interface. There are simple basic socio-technical principles on which everything is built.

[CONCRETE](concrete.html) is a programme for minimal digital foundations that people and organisations can co-adopt. This note gathers the principles those foundations have to keep. The live corpus does not yet list the finished set. This draft starts from the material already named.

## Why principles come first

The programme site says it is impossible to get the most out of a tool that a person does not understand and cannot predict. To act efficiently and effectively, people need to be able to reason about the consequences of actions and events. Inaccurate understanding leads to inappropriate risk: too much risk, which can end in shock failures and, at the extreme, death; or too little risk, which leads to underperformance that often goes unrecognised.

The humans-and-risk page repeats that need. Understandability, predictability, and dynamic risk management sit together. Users are continuously trying to take actions that represent the best risk–reward trade-off they can make. CONCRETE cannot solve risk. It can recognise risk and support the tools and processes around it. Even with a small set of understandable principles, the result will still be a complex system of systems.

The socio-technical draft in this repository says the Alignment Problem is the gap between what people think a tool might do and what it actually does. That draft treats the gap as a reason for CONCRETE to rest on principles that are simple to understand, and it points to this note for the fuller account.

Briefing slides name CONCRETE’s single most important design principle as user-centric. The work is socio-technical. It fits the users and supports the teams. The same slides say CONCRETE is an addition to today’s digital landscape, offered when people need tools with useful properties, primarily security, collaboration and interoperability, and dynamic risk–reward management.

## The four basic needs as a starting point

The programme site starts from a small set of basic user needs. Those needs are enough to limit the technical design space. The site also says they are by no means the only user needs, and not necessarily the most important. They are a useful starting point.

The four needs named there are:

- **A single ecosystem for collaboration and teamwork.** Independently built systems force each team to make its own design decisions. Those decisions become barriers. Users need one ecosystem that technically minimises barriers to efficiency, cooperation, and teamwork. Barriers can still exist. They should come from human choice, need, trust, and sometimes law.
- **Understandability and predictability.** People need to understand a tool and to predict what it will do. In a shared environment, one user’s actions should not inappropriately affect someone else. The site’s phrase is that there should be no ghosts playing tricks in the machine.
- **Dynamic risk management in a dynamic world.** A risk–reward balance that is appropriate at one moment may be inappropriate the next. Local people need to make those choices, in the spirit of mission command: act within an established intent, with flexibility and speed.
- **Distributed and decentralised.** Centralised approaches pre-bake risk into a system. Centralisation itself can still be useful. A centralised overlay can sit on a distributed and decentralised base. The reverse is not true. Resiliency, redundancy, and flexibility need to be available as the norm.

September’s residue list already records those four needs: collaboration, understandability, dynamic risk, and decentralised-by-default.

The foundation page says these four needs are enough to jump to the technical stack. The stack is a sketch of one abstract node. The site says the sketch should not be taken literally. Many component names are shorthand. The next pages do not add more stack components. They add configuration: security, risk, access, provenance, and resource management.

## Understandable and predictable for all users

The author’s present wording, matching the briefing slides, is that CONCRETE must be understandable and predictable for all users, including children. The programme site’s home page already expects a diverse group to engage with the work: politicians, scientists, engineers, parents, children, everyone.

The maths-standards page ties this need to calculation. In a distributed system, the outcome of a calculation should not depend on where it ran. A result that changed from node to node would break understandability and predictability. [Maths](maths.html) already says CONCRETE needs shared mathematical standards so a calculation, a comparison, and a recorded uncertainty do not depend on which node ran them.

Understandability here is a property of the foundation and of the tools people use. A child, a parent, or a specialist should be able to hold a working account of what the system will do. The slides say this is not only interface simplicity for show.

## Socio-technical principles and technical principles

The briefing slides speak of simple basic socio- and technical principles. The socio-technical draft already says tools are made for people, and that the socio- part asks what people need. The technical part is a means to that end.

The sources name several principles without yet gathering them into one official list:

- User-centric, socio-technical design.
- Understandable and predictable for all users, including children.
- A single ecosystem that minimises technical barriers to teamwork.
- Local, dynamic risk–reward choice.
- A distributed and decentralised base, on which centralised overlays may sit.
- The foundation as simple as possible, and no simpler. Remaining choice is left to the toolmakers.
- Security boundaries that stay important, with more sophisticated tools than the paper era.

This draft keeps those named principles. It does not invent a numbered canon beyond them.

## What September and December already built

September’s lab shows a few of these principles in a small beat. A durable name stays. A ContentHead moves only after a covering authority. A denied mutate fails closed, and the veneer shows that denial. Those checks are predictable. They are not yet the full socio-technical account of principles for children, families, or a whole society.

December documents the same beat, and documents maths and uncertainty with the rest of the foundation. This note is the place for the principles themselves.

The consulted papers do not discuss CONCRETE’s user principles. One paper uses “principle” for a narrower architectural point about node identity and network location. That is a different use of the word.

## Open points

The sources say there is a small set of easy-to-understand principles. They do not yet publish that set as a finished list. The humans-and-risk page still carries a placeholder link for it.

They do not settle how a child, or any other non-specialist, is shown those principles in a tool.

They do not settle which of the named principles are socio- and which are technical, beyond the slides’ pairing of the two.

They do not settle how “no ghosts in the machine” is checked in a running circle.

The four basic needs are a starting point. The site says they are not the only needs, and not necessarily the most important.

## Tie-in to Helen and Alice

Helen founds a Circle of Trust. Alice is admitted, logs in, and authors an information object. If Alice later tries to advance Helen’s object without a covering authority, OTP fails closed and Godot shows that denial. That beat is understandable and predictable: the name stays, the head moves only with a covering grant, and a refusal is visible.

A principle that a child could follow is the same shape. A person can see who acted, what name was involved, and whether the grant covered the act. The Helen and Alice scene is the daily test of that predictability. It does not yet show the fuller set of principles in a family or school setting.
