---
id: voucher
title: Voucher
layer: authority
prerequisites: [authority, financial-style-resource-management]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Voucher

> **Concept Primer.** A voucher is a time-limited economic permission. Many acts need both a covering authority and a voucher. The two gates stay distinct. Paying does not mint an authority. An authority does not by itself pay for the work.

A voucher sits under [Financial-style models for resource management](financial-style-resource-management.html). That note is the principle. This note is one instrument. The pairing of a covering authority and a voucher is the [dual gate](dual-gate.html).

A voucher is time-limited economic permission, issued within a circle, required alongside the access grant for many mutations and maintenance. Processing, storage, and bandwidth have to be paid for. Financial tokens also limit how far a stolen grant can reach.

**Authority** is the boss-to-user grant. **Capability** is the seL4 token. A voucher is a third thing: economic permission. The market, the ledger encoding, and the fairness rules are still open. The tokens are the easy part. The market needs human-in-the-loop experiment.

King is the first issuer in a fresh circle. Later bosses may flow vouchers inside bounds that trace back to that start.

## Tie-in to examples

Helen founding the circle and Alice authoring an object in [Helen and Alice](helen-alice.html) currently run without a voucher check. That lab omission is not the product rule. When vouchers arrive, Alice’s covering authority still has to stand on its own.
