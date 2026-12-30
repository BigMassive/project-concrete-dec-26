---
id: intent
title: Intent
layer: names
prerequisites: [principal]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Intent

> **Concept Primer.** Identity asks who is acting. Intent asks what that person meant to do. A genuine login can still precede an act the person did not mean: a manipulated payment, a grant they did not understand, a click on the wrong object. CONCRETE needs both questions. Identity first. Intent as well.

A system that only checks identity will treat a stolen session, a confused confirmation, and a willing act as the same event. They are not the same.

## Who, and what they meant

[Principal](principal.html) names the person. [Distributed identity](distributed-identity.html) grades the evidence that the seated person is that principal. [Authority](authority.html) says what that person may do. Intent asks whether this particular act is the act they meant to authorise: this object, this recipient, this grant, this payment.

A person can be correctly identified and still be rushed, misled, or shown the wrong details. The authentication can succeed. The intent can fail.

## Binding the act to the meaning

Intent is easier to check when the act is bound to a clear statement: this DID, this commit, this verb, this amount. A vague “OK” on a crowded screen is a weak intent record. A confirmation that names the object and the consequence is a stronger one.

[Wendy-link](wendy-link.html) citations already keep the version that was current when a link was written. Intent wants the same honesty: the person approved this version, not “whatever is current now.”

[Reverse authentication](reverse-authentication.html) is the other direction: the person checks that the system is the system they meant to use. Intent and reverse authentication meet at the moment of a consequential act.

## What this note does not settle

The confirmation ceremony, the record of intent, and the rule for acts by software agents are still open. This note does not invent them.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Alice authors an information object. The beat checks that she holds a covering authority. It does not yet record that she meant this object, this text, and this reader list.

A later telling can add a confirmation that names the act, without treating login as proof of intent.
