---
id: reverse-authentication
title: Reverse authentication
layer: names
prerequisites: [principal, node]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Reverse authentication

> **Concept Primer.** Ordinary authentication asks whether the user is the right person. Reverse authentication asks whether the system is the right system. The user should be able to check that the node, the circle, and the screen in front of them are genuine before they type a secret or approve an act.

If only the system checks the user, a fake console can collect a PIN, a key paper, or a confirmation. The user did everything “correctly.” They were talking to an impostor.

## Both directions

Mutual authentication means both sides check. The system checks the user. The user checks the system. Reverse authentication is the second half. It is easy to skip, because the machine usually starts the conversation.

A browser padlock is one familiar form: the client software checks a server name. A person still needs a check they can understand. A launch secret, a phrase the genuine node can show and a fake cannot, or a hardware fact the node can prove, are candidate forms. The product ceremony is still open.

## Why CONCRETE needs it

A [node](node.html) is a computing participant. A user sits at a console. If that console is not the node they think it is, every later check is standing on a lie. [Hardware identity](hardware-identity.html) names the box. Reverse authentication lets the person use that name.

[Intent](intent.html) asks whether the person meant the act. Reverse authentication asks whether they were talking to the system they meant to use. Both have to hold.

[Trusted hardware](trusted-hardware.html) can help a node show that it is the box it claims to be. [Zeroise](zeroise.html) clears secrets. It does not prove identity. A static phrase on a screen can be relayed by a fake console. A fresh node at genesis may have no shared phrase yet. The person-facing check is still open.

## What this note does not settle

The launch challenge, the display the person sees, and the rule when the check fails are still open. This note does not invent them.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Helen powers the node and founds the circle. The beat does not yet ask Helen to check that the console is the genuine node before she enters a secret.

A later telling can add that check, so a fake laptop cannot harvest the genesis papers.
