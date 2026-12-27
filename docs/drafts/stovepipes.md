---
id: stovepipes
title: Stovepipes
layer: programme
prerequisites: [computing-pre-history]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
---

# Stovepipes

> **Concept Primer.** One of the key anti-patterns that CONCRETE seeks to recognise and overcome is the concept of stovepipes. There are many causes of stovepipes in today’s digital systems, including commercial locking, security misalignment, ontological misalignment, and a lack of flexible (yet dependable) software approaches.  These can cause profound ethical issues and/or act to reduce our digital potential. Other projects have adopted pseudo-utopian happy-clappy ideal where people are expected to share everyting - CONCRETE does not do this.

A stovepipe, silo or walled-garden (other names are available) is something that acts as a boundary to
prevent smooth working and collaboration. This can prevent smooth operation, or create ethical issues, for an individual, team, or more distributed group of people.   is a narrow vertical stack that keeps data,
meaning, and work inside one tube. Closed internals, unshared meaning, mismatched
security walls, organisational boundaries, and commercial moats reinforce one another.
Moving bytes is rarely the hard part. Reading, trusting, joining, and leaving the data
is.

The programme site names independent construction as the dominant factor: without a
common foundation, each team is free, and often forced, to make its own design
decisions. Those decisions become barriers. The layers below are some of the places that
happens. There are other sources. This note does not claim a complete catalogue.

```mermaid
flowchart TB
  market[Commercial moats]
  org[Organisational silos]
  security[Security boundaries]
  meaning[Meaning and ontology]
  internals[Software internals]
  internals --> meaning --> security --> org --> market
```

Digital stovepipes stack from software internals up to commercial moats. Each layer can
trap data on its own. Together they make the tube harder to leave.

## Software internals

Individual programs act as stovepipes by default. Operating systems isolate each running
process in its own protected virtual address space. Applications organise internal data
for local speed rather than outside inspection. Creative, engineering, and productivity
tools often save opaque binary files or custom local schemas filled with unnamed fields,
numeric identifiers, and internal flags. Key rules, such as how a total recalculates or
when a state becomes valid, sit inside application code rather than the stored bytes.
Developers rename tables or change layouts between releases. Commercial vendors also
keep formats closed, or limit automation, to reduce the ease of moving work elsewhere.

Two programs on the same machine cannot read each other’s live state without source
code, deep context, or fragile reverse engineering that breaks on updates. Generic
exports such as CSV or PDF produce a flat snapshot. Live formulas, styles, edit history,
and cross-references are stripped out.

## Meaning and ontology

Even when files or interfaces are readable, systems rarely share an explicit ontology
for what records represent, how they relate, and which rules govern them. Separate teams
reuse the same column name for different realities, or describe the same entity under
different labels. Finance may track cost centres, engineering teams, and strategy
initiatives. Definitions such as what qualifies as revenue, or when an order is valid,
remain buried inside code. Software platforms also build vendor-owned semantic layers on
their own data stores, and those layers stop at each platform’s edge.

Cleanly exported fields can silently combine incompatible counts, such as mixing
prospects, paying accounts, and cancelled users under one customer column, with no
technical error. Cross-team questions become unreliable or impossible to answer
directly. Vendor-hosted ontologies add a new translation boundary between platforms.

## Security boundaries

Organisations build closed systems and wrap each one in security controls shaped by its
own threat model, regulator, and breach history. One company relies on Microsoft Entra
ID, another on Okta, and a third on local certificates. Teams lock databases inside
private VPCs, IP allow-lists, and VPN tunnels, and protect stored records with
customer-managed encryption keys or hardware security modules. Healthcare rules, banking
controls, ISO certifications, and data-residency limits add distinct audit logs and
approval chains. Security-by-obscurity habits and lengthy third-party review add further
friction around closed internals.

Physically straightforward transfers become slow cross-border negotiations, even when
both sides agree to share the same dataset. External tools cannot index or join
encrypted records without key sharing. Third-party integrations face long
questionnaires, restricted scopes, and extra licence tiers before they pass the gate.
Security boundaries remain important. The stovepipe problem is that mismatched walls
often block sharing that the parties already want.

## Organisational silos

Funding and governance structures routinely favour isolated stacks.
Programme-by-programme budgets reward managers for delivering a single project on time
rather than negotiating shared dependencies with neighbouring teams. Separate
departmental buying lets each unit pick tools suited to local habits. Mergers and legacy
estates leave behind mismatched formats and protocols. Some organisations isolate
channels deliberately to limit the damage of a leak or breach. Engineering teams
occasionally avoid external dependencies so upstream updates cannot break builds or
delay releases.

Staff copy and re-key information across separate tools, and maintain brittle
point-to-point bridges whenever two systems must connect. Decision-makers lose
cross-team context, or receive raw, unvetted material routed up a single narrow channel.
Scattered copies of data make oversight harder across the organisation.

## Commercial moats

Dominant software providers build limit pricing on top of technical and organisational
lock-in. Uploading data into major clouds is typically free, whereas pulling large
volumes back out carries asymmetric exit fees after a small free tier. Cross-cloud
licensing rules make running widely used server and database products costlier on rival
clouds than on the vendor’s own platform. Single-contract enterprise bundles fold office
apps, security, databases, and AI add-ons together, on top of the work of rebuilding
integrations, migrating formats, and retraining staff.

Vendors can hold prices just below the pain threshold of leaving, preserving high
returns without triggering widespread switching. Annual migration rates stay very low
even when competing tools cost less on paper. Standalone challengers struggle to scale
before their core feature is absorbed into an incumbent’s renewal bundle.

## Bridges

Joining these tubes with bridges or translators is a tempting repair. That repair is the
subject of [Bridges](bridges.html). Stovepipes are part of the history that CONCRETE is
built to answer. Computing pre-history already says that disliked inheritances can be
changed. These tubes are one of those inheritances.
