---
id: computing-pre-history
title: Computing pre-history
layer: programme
prerequisites: []
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Computing pre-history

> **Concept Primer.** Computing rests on maths, physics, and a long run of engineering decisions. Some of those decisions have been baked in over time. Computing is socio-technical. If there are things we do not like, we can change them.

The mathematical idea comes first. Alan Turing formalised a universal computer: a machine that can carry out any computation that can be written as a procedure. John von Neumann’s stored-program design put program and data in the same memory, so one machine could be loaded with different work. Most everyday computers are still universal Turing machines in that practical sense. Given enough memory and time, they can run any program.

Physics then makes such a machine real. A device must hold a state and switch it. Valves, then the transistor, then integrated circuits, are engineering answers to that physical need.

Analog and digital computers both use physics, and they use it differently. An analog computer represents a quantity as a continuous physical value, such as a voltage, and lets that value vary smoothly. A digital computer represents a quantity as a discrete state. Those states change over time. A clock is the usual way of organising that change: the machine holds a state, the clock ticks, and the state is allowed to become the next state. Digital computing is therefore a history of states, not only a calculation of a value.

Useful individual computers follow. Those computers are then linked, first in small networks, then at global scale.

That path is a history of choices. Mathematics gives the universal machine. Physics gives a switchable state. Engineering turns those ideas into machines people can use, then into machines that can talk to each other. Each step leaves decisions behind: how a machine is built, how it stores a program, how it is named, how it is connected, and how people are expected to work with it.

Some of those decisions stay. Later systems inherit them as if they were the nature of computing. Mutable files, desktops, and email are examples of inheritances that later feel ordinary. They were designed. A designed thing can be kept, or it can be changed.

There are caveats. Not every digital technology is a general-purpose stored-program computer. Specialised hardware such as ASICs, FPGAs, and GPUs is built for a narrower job. Photonics and quantum computing sit further from the everyday Turing-machine picture. [Technology](technology.html) records that these devices will change. [Photonics and chips](photonics-and-chips.html) is the longer account of the chip and light side of that caveat. Finite machines also cannot hold every real number: binary floating point is already a decision about how to be approximate. CONCRETE’s interest is the foundations people actually live with, including those specialised devices when they join the same socio-technical world.

Today’s landscape is therefore not a mathematical certainty. It is a social and engineering result. Change is possible. This pre-history is here so later questions can ask why a foundation is the way it is, before asking what a better foundation would be.

## Running example

This note has no CONCRETE running example, on purpose. Computing pre-history is background for why today’s foundations are the way they are. It is not itself a CONCRETE scene. The default `example_scene` remains `helen-alice` because the graph requires that field.
