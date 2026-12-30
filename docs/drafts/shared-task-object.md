---
id: shared-task-object
title: Shared task object
layer: programme
prerequisites: [distributed-and-decentralised, iota]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Shared task object

> **Concept Primer.** A shared task object is one way to do financial-style resource management in a distributed and decentralised setting. The task holds the money in escrow. Each participating node keeps a local journal of work done. A settler reads those journals, pays for the work, and can stop the work when the funds run out. **Shared task object**, **node journal**, and **settler** are the three devices of that approach.

[Financial-style models for resource management](financial-style-resource-management.html) is the principle: processors, storage, and bandwidth stay finite, so people pay, gift, and price their use. A [voucher](voucher.html) is one instrument. The [dual gate](dual-gate.html) keeps payment apart from [authority](authority.html). This note is an implementation approach for that principle when many nodes, and perhaps many [Circles of Trust](circle-of-trust.html), take part, and there is no single cashier who can see every machine.

[Distributed and decentralised](distributed-and-decentralised.html) already says a design that assumes one centre will later struggle. Task payment has the same problem. If one office holds the only account of who did the work, that office is a centre. The three devices below keep the shared facts on a ledger, the local facts on the node, and the settlement as a named act.

## Why three devices, not one

Think of a shared job: several nodes store files, run a calculation, or keep a service up. Someone has put funds aside for that job. Each node does some of the work. At the end, or along the way, the funds have to move to match the work.

If every node wrote its claim straight onto a public ledger, the ledger would fill with noise, and a node could claim work it did not do. If one supervisor kept the only timesheet, that supervisor could favour one party, or fail, and the job would stall.

So the approach splits the job into three records:

1. the shared task object, which everyone can see
2. the node journal, which stays on the node that did the work
3. the settler, which brings those two together and moves the money

## The shared task object

The shared task object lives on [IOTA](iota.html), the ledger of a Circle of Trust. It is the public face of the job.

It holds, at least:

- the escrow: funds set aside for this task, including funds gathered from more than one payer
- the list of participant node journals: where each node’s local account of the work can be found
- enough identity for the task to be named, so a voucher, a grant, or a later audit can point at it

Escrow means the money is reserved. It is not yet paid out as wages or fees. A crowdfunded task can gather funds from several parties into that same reserve. The task object does not, by itself, prove that the work was done. It proves that the funds exist, and which journals belong to the task.

The ledger is treated as open. Confidentiality of the work itself is a separate matter of keys and grants. The task object can name a journal without publishing the private contents of that journal.

## The node journal

A node journal is the local account of work this node did for this task. It lives on the node, in the product story on [seL4](sel4.html). It is not the circle’s public ledger.

The journal can record storage used, compute used, bandwidth used, or another named unit of work. It is a timesheet, not a grant. Doing the work still needs a covering authority. Paying for the work still needs funds. The journal is the evidence the settler later reads.

Because the journal is local, a node can keep working when the network is slow. The journal is also a secret of the node until the settler, or another authorised reader, is allowed to see it. A boss or an auditor may later need a path into that record. That path is still open. Remote reading of a journal is not the same as remote expunge of keys.

The journal must not hold the user’s private keys. Encrypted recovery of tasks, if added later, still follows use-not-see.

## The settler

The settler is the component that reconciles the journals against the shared task and performs settlement.

In ordinary language, the settler:

- watches the task
- reads the participant journals it is allowed to read
- checks that the claimed work matches the task
- moves money, for example with an IOTA programmable transaction
- zeroes or closes the journals it has settled
- stops the work when the funds run out

Stopping work when funds run out is part of the financial gate. A node that keeps consuming storage or compute after the escrow is empty would spend a resource nobody paid for. The settler is the named party that can halt that spend.

If a lab uses a privileged supervisor as the settler, that supervisor must be labelled as harness. A product settler should not become a hidden centre of the mesh. Who may act as settler, and whether more than one settler may serve one task, are still open.

Settlement is not an authority. Paying a node does not grant that node a new verb. A covering authority still has to stand for the work itself.

## How the three work together

A simple telling:

1. Someone creates a shared task object and places funds in escrow.
2. Nodes that will do the work are named, and each starts a journal for that task.
3. The nodes do the work, under covering authorities, and write the work into their journals.
4. The settler reads the journals, pays from the escrow, and records the settlement.
5. If the escrow empties, the settler stops the work.

A voucher can fund the escrow. A dual-gate check can refuse a node that has funds in the task but no covering authority, or a covering authority but no remaining funds.

## Partition safety

A distributed network can split. Some nodes may still see each other, and not see the rest. If both sides keep spending from the same escrow, the task can overspend.

The sketched safety rule is: nodes watch the ledger for signs that connectivity has fallen below two-thirds. Nodes in the same partition, on the same task, cooperate so they do not overspend. The exact protocol is still open. The duty is not: a split must not become a way to spend the same funds twice.

## What this approach is, and is not

It is one implementation approach for financial-style activity on a distributed and decentralised base.

It is not the whole market. Price setting, accrual, and the join to an external currency stay with the financial-style principle.

It is not a substitute for authority. A paid task without a covering grant is still a refused act.

It is not yet built in the genesis scene. Helen and Alice currently run with payments off. That omission is a lab fact. It is not the product rule.

## What this note does not settle

The journal format, the settler’s appointment, the settlement transaction, the two-thirds watch, and the auditor’s path into a journal are still open. This note does not invent them.

## Tie-in to running examples

[Helen and Alice](helen-alice.html) founds a circle and authors an object without a task escrow. A later telling can add a paid workspace run: the shared task holds the funds, the node journals the work, and the settler pays or stops.

[Manufacturing](manufacturing.html) already has several organisations, each with its own Circle of Trust, cooperating on one shortage. A shared task across those circles would still need a rule for which ledger holds the escrow. Merging the circles is not that rule.

[North Sea Drift](north-sea-drift.html) already names resource management between groups. A priced use of radar, compute, or bandwidth is a task: funds in escrow, journals of work, and a settler that can stop the spend.
