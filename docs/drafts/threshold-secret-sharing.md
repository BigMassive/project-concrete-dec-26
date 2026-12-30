---
id: threshold-secret-sharing
title: Threshold secret sharing
layer: programme
prerequisites: [iota, maths, distributed-security]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Threshold secret sharing

> **Concept Primer.** Threshold secret sharing splits one secret into many shares. Any large enough set of shares can rebuild the secret. Any smaller set learns nothing useful. No single holder has the whole key. In CONCRETE this can sit as a higher layer on an [IOTA](iota.html) base: the ledger keeps names and heads; the shares keep the master secret that unlocks content.

A master key that lives in one laptop is a single point of failure. Steal that laptop, and the circle’s locked objects can fall with it. Split the key, and a thief needs several independent holders.

## The simple picture

Imagine a treasure whose lock needs three keys, and five people each hold one key. Any three can open it. Any two cannot. Losing one key does not lose the treasure. Stealing one key does not steal the treasure.

Threshold secret sharing is that idea, done with mathematics rather than metal keys. The secret is a number. Each share is another number. The shares are made so that the threshold number of them determines the secret, and fewer than that leave the secret completely undetermined: every possible secret is still equally possible.

A common method is Shamir sharing. Picture a curve on a graph. The secret is where the curve crosses the upright axis. Each share is one other point on that curve. Two points fix a straight line. Three points fix a quadratic curve. Fewer points leave many curves possible, so the crossing stays unknown. The arithmetic is done in a finite field, so the numbers stay exact.

## Why rotation matters

A share can leak slowly. One holder is phished this year. Another laptop is stolen next year. If the shares never change, a patient attacker can collect a threshold over time.

Rotation, also called proactive refresh or resharing, replaces the shares without changing the secret. Each holder helps make a fresh set of shares for the same master key. Old shares are destroyed. After rotation, a share stolen last month does not combine with a share stolen this month. The attacker has to collect a full threshold inside one period.

The public face of the key can stay the same. Names and locks that depend on the master secret do not all have to be rewritten. That is why rotation is cheaper than inventing a brand new master key, and why it is the right tool when shares may leak but the master secret itself has not been rebuilt by an attacker.

If the master secret itself is believed compromised, rotation of shares is not enough. The secret has to change, and objects have to be re-locked. Those are different emergencies.

## MPC: computing without assembling the secret

Multi-party computation, **MPC**, lets several holders use their shares to do a job without putting the whole secret back together in one place. Recovering a [K_DAG](k-dag.html) for a name, or rotating shares, can be an MPC act. The master secret is used. It is not parked, whole, on one node.

That is the point. If every recovery first rebuilds the master key on a single machine, the split still protects the stored shares, but the rebuilt key is exposed while it sits whole. Recovery should put the needed object key into the reader’s vault without parking the master secret in the clear.

## A higher layer on an IOTA base

IOTA, in this corpus, is the distributed ledger for a [Circle of Trust](circle-of-trust.html). It holds durable names and ContentHeads. The ledger itself is treated as open. Confidentiality is a separate matter of keys and grants.

Threshold sharing and MPC sit above that base. They do not replace IOTA. They do not store the master secret on the ledger. Validators or other named holders can keep shares. The ledger can record that a rotation happened, which epoch is current, and which holders took part, without recording the shares themselves.

A moderate circle might have on the order of twenty validators. That number is a sketch, not a frozen rule. The threshold, the holder set, and the rotation period are still open.

IOTA’s tangle can keep working when part of the network is detached. A threshold scheme has to say what happens in that split: which holders can still recover a key, and how double recovery is prevented. That join is still open.

## What this protects, and what it does not

It protects a master secret against theft of fewer than the threshold of shares, and against loss of enough shares that the threshold can still be gathered. A 2-of-5 split fails if two shares are stolen, even though two is a minority. A 5-of-9 split can survive more lost shares than a 2-of-3 split.

It does not replace [authority](authority.html). A recovered K_DAG still needs a covering grant before a person may read.

It does not protect a holder who gives their share away.

It does not make a weak threshold safe. A 2-of-3 split is easier to gather than a 5-of-9 split. A 2-of-3 split also survives only one lost share. A 5-of-9 split can survive four lost shares. The numbers are a risk choice.

## What this note does not settle

The threshold, the holder set, the rotation period, the MPC protocol, and the record of an epoch on IOTA are still open. This note does not invent them.

## Tie-in to examples

[Helen-Alice](helen-alice.html) founds one circle on one laptop. The beat does not yet split a master key.

[Manufacturing](manufacturing.html) already has several Circles of Trust. Each circle would keep its own master secret. A shared task across circles is not a reason to merge those secrets.

[North Sea Drift](north-sea-drift.html) already withholds classified sharpness. A circle master secret, split and rotated, is one way the lock on that sharpness need not sit in one vessel’s safe.
