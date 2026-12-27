---
id: voucher
title: Voucher
layer: authority
prerequisites: [authority, king]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Voucher

> **Concept Primer.** A voucher is a time-limited financial grant. Many acts need both a covering authority and a voucher. The two gates stay distinct. Paying does not mint an authority. An authority does not by itself pay for the work.

September vocabulary: funding or voucher is time-limited economic authority, King-issued within a circle, required alongside the access grant for many mutations and maintenance. Briefing slides: processing, storage, and bandwidth must be paid for; financial tokens also limit blast radius. ADR 0005: the first slice does not require the dual gate.

December keeps authority for the boss-to-user grant and capability for the seL4 token. A voucher is a third thing: economic permission. The sources do not settle the market, the ledger encoding, or the fairness rules. Briefing slides say the tokens are the easy part; the market needs human-in-the-loop experiment.

## Tie-in to Helen and Alice

Helen founding the circle and Alice authoring an object currently run without a voucher check. A later briefing must not treat that lab omission as the product rule. When vouchers arrive, Alice’s covering authority still has to stand on its own.
