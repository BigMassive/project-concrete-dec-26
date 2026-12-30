---
id: dual-gate
title: Dual gate
layer: authority
prerequisites: [authority]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Dual gate

> **Concept Primer.** Many acts need two separate permissions: a covering [authority](authority.html), and a financial permission such as a [voucher](voucher.html). Each gate has its own primary purpose. Together they also act as complementary security measures. Paying does not mint an authority. An authority does not by itself pay for the work.

An authority is what one user gives to another. It says who may do what, on which resource. A financial permission says that the act can be paid for: processors, storage, bandwidth, or another finite resource. Those are different questions. CONCRETE keeps them apart, and then asks both.

[Financial-style models for resource management](financial-style-resource-management.html) is the principle behind the financial gate. A voucher is one instrument under that principle. This note is the pairing.

## Two primary purposes

The authority gate answers: is this person allowed to do this? Without a covering authority, nothing on the critical path proceeds. A boss grant, a reader list, and a fail-closed check belong here.

The financial gate answers: can this use of a finite resource be paid for? Processors, storage, and bandwidth stay finite even when demand is large. Tokens, vouchers, or similar let people pay, gift, and price that use. A voucher can expire. A voucher can be limited to a task, a store, or a span of bandwidth.

A person who holds a grant and no funds cannot spend the circle’s capacity. A person who holds funds and no grant cannot take an act the circle has not allowed. Each gate does its own job.

## Complementary security

The two gates also protect each other.

A stolen authority without a matching voucher should not be enough to run a costly act, copy a large store, or flood a link. The financial gate limits how far a stolen grant can reach.

A stolen voucher without a covering authority should not be enough to read a closed object or run a workspace the person was never granted. The authority gate stops funds from becoming a skeleton key.

That is strength in depth. [Distributed security](distributed-security.html) already says many mechanisms work together, and that each may be compromised. The dual gate is one such pair: access control and resource control, each able to refuse when the other has failed.

The two checks stay distinct in the log. A refusal should say which gate failed, without turning a missing voucher into a fake missing authority, or the reverse.

## What this note does not settle

Which acts require both gates, how a voucher is spent, whether some maintenance acts are exempt, and how a dual-gate refusal is shown to the person are still open. The Helen and Alice lab currently runs without a voucher check. That omission is a lab fact. It is not the product rule.

## Tie-in to running examples

In [Helen and Alice](helen-alice.html), Alice may run a workspace she has been granted. She may not run W1. The denial is the missing covering authority. A later telling can add the second gate: Alice holds the grant, and still needs a voucher to pay for the run.

[Manufacturing](manufacturing.html) already spans several Circles of Trust. A shared workflow that ignored either gate would let a grant, or a purse, do work the other gate was meant to stop.

[North Sea Drift](north-sea-drift.html) already names resource management between groups. A priced use of radar, compute, or bandwidth would still need the covering grant as well as the payment.
