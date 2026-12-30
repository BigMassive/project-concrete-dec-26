---
id: no-ghosts-in-the-machine
title: No ghosts in the machine
layer: programme
prerequisites: [principles]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# No ghosts in the machine

> **Concept Primer.** In a shared CONCRETE environment, one user’s actions should not inappropriately affect someone else. There should be no ghosts playing tricks in the machine. A person needs to be able to reason about what happened, who acted, and why the system did what it did.

This is a sub-principle of [Principles](principles.html). The author’s present wording lists it first among the principles that currently link to understandability and predictability.

The programme site places the phrase under understandability and predictability. People need to understand a tool and to predict what it will do. In a single collaborative environment it is also important to guard against one user’s actions inappropriately affecting someone else. The site’s phrase is that there should be no ghosts playing tricks in the machine.

The spacetime-management page uses a related phrase. Users do not want unknown ghosts in the machine. A clock resynchronisation that jumped a vehicle’s navigation solution, and then moved the vehicle, would be that kind of hidden cause.

## What a ghost would be

A ghost is a change a person cannot account for from the principles they were given. Hidden last-write-wins, a veneer that invents a successful head, a calculation that depends on which node ran it, or a clock jump that nobody can see, would all be that shape.

Live [Ground truth](ground-truth.html) already refuses one split: Godot stores no durable head. Live [Maths](maths.html) already says a calculation, a comparison, and a recorded uncertainty must not depend on which node ran them. Live [ContentHead](content-head.html) already says a denied mutate leaves the head where it was. Those notes are the December places for those checks. This note is the principle they serve.

September’s lab already fails closed when a covering authority is missing. That is a lab fact. It is not yet a full account of every hidden cause a shared circle could produce.

## Open points

The sources name the principle. They do not settle how “no ghosts in the machine” is checked in a running circle.

They do not settle which hidden causes belong under this principle, and which belong under clocks, maths, or access control.

The consulted papers do not discuss this phrase.

## Tie-in to examples

In Helen and Alice, Alice should be able to start a process that no other user, other than those with authority, can modify outwith the rules of CONCRETE. If Alice later tries to advance Helen’s object without a covering authority, OTP fails closed and Godot shows that denial. The name stays. The head moves only with a covering grant. A refusal is visible.

North Sea Drift would show the same principle for measurements: a fused track that dropped a clock bound, or a clock jump that nobody recorded, would invent a sharpness or a cause the parties cannot see.

Manufacturing would show it for collaborative work: a new user should be able to grasp, in a few minutes, that another party cannot silently rewrite their work.
