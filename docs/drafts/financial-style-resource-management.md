---
id: financial-style-resource-management
title: Financial-style models for resource management
layer: programme
prerequisites: [principles]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Financial-style models for resource management

> **Concept Primer.** Processors, storage, and bandwidth stay finite, even when demand is large. CONCRETE’s present principle is to manage that finite supply with financial-style models: tokens, [vouchers](voucher.html), or similar, so people can pay, gift, and price the use of digital infrastructure.

This is a sub-principle of [Principles](principles.html).

[CONCRETE](concrete.html) already names resource management as one of the minimal digital foundations, with security, data, information, and computation.

## Why a financial-style model

Removing stovepipe barriers brings resource allocation to the fore. Inside a closed stack, capacity is a local habit and often goes unnoticed. On a shared foundation, many parties draw on the same processors, storage, and bandwidth. Some rule has to say who may use what, and when.

The present CONCRETE claim is that a financial model is the known way to do that among disparate groups. Readers are still asked to test that claim and to look for a useful alternative. Those two sentences stay apart.

In outline, personnel use digital finance tokens to pay to use processors, storage, and bandwidth anywhere within their network. Supply and demand pricing is the named driver of efficiency. Inside an organisation, senior personnel flow digital funds, vouchers, or similar to the people and sub-organisations they want to achieve their goals. Everyone understands money. That familiarity is part of the socio- case.

## Vouchers

A [voucher](voucher.html) is a time-limited economic permission. King, or a later boss, can issue vouchers that flow inside a Circle of Trust. Many acts need both a covering [authority](authority.html) and a voucher. The two gates stay distinct. Paying does not mint an authority. An authority does not by itself pay for the work. [Dual gate](dual-gate.html) is the note that treats those two requirements together.

A voucher can expire. A voucher can be limited to a task, a store, or a span of bandwidth. A military-style voucher may be meant to be spent, not hoarded. Whether a person or a sub-organisation may accrue funds is still open.

[IOTA](iota.html) can mint unforgeable tokens: notes, vouchers with expiry, tickets. Those tokens can underpin this principle. A ledger token is not automatically an authority, and not automatically a seL4 capability.

[Shared task object](shared-task-object.html) is one implementation approach for this principle in a distributed and decentralised setting: escrow on the ledger, a local node journal of work, and a settler that pays or stops the work.

## Dual gate

The financial mechanism is a second, separate form of access control. A person needs the covering grant, and also a financial token, to achieve something. That pairing is the [dual gate](dual-gate.html). Each gate has its own primary purpose. Together they also act as complementary security measures: a stolen grant without funds, or stolen funds without a grant, should not be enough.

The Helen and Alice lab beat does not run a voucher check. That omission is a lab fact. It is not the product rule.

## What this note does not settle

Voucher versus money, accrual, price setting, and the join between an internal financial mechanism and an external one such as satellite bandwidth are still open. A digital national currency is a separate musing. This note does not invent the market.

## Tie-in to examples

Helen founding a circle and Alice authoring an object currently run without a financial check. A later briefing must not treat that lab omission as the product rule.

[North Sea Drift](north-sea-drift.html) is already named as a place to see dynamic risk and resource management between groups. It does not yet walk a priced use of radar, compute, or bandwidth.

[Manufacturing](manufacturing.html) would show the same principle across Circles of Trust: design, tooling, stock, and logistics all consume finite digital and physical resources.
