---
id: bbac-governance
title: Boss-based access control
layer: authority
prerequisites: [authority, data-object, bootstrap-authority, info-object]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Boss-based access control

> **Concept Primer.** Boss-based access control is the socio-technical rule for raw data. The data is the King’s. Nobody self-authorises. A boss and a user seek the dataset with the least potential information content that can still do the task. The boss gives the final authority. Guards monitor. The grant is logged.

BBAC is the briefing and site name for this approach. The letters follow ABAC and RBAC. The idea is different: access is a local risk–reward decision by a boss, in a distributed circle, rather than a central rule set. This note keeps the idea. The short name may stay.

## Data, not information

Most people, most of the time, do not read raw data. They use a tool that turns data into something a person can see or hear. Raw-data access matters when someone is making a tool or doing analysis.

Data has potential information content. It can be turned into information. Information is something a person can know and act on. Two datasets can concern the same subject and still differ sharply in what they would reveal. Metadata records that risk, points to alternatives, and can point to tools that reduce what a dataset would reveal. Everyone may add to that guidance.

Giving someone data whose risk is inappropriate is not yet the breach. The breach comes if that person turns it into information and acts. Accessing the data behind a piece of information is a special case. The site says that act should raise a guard alarm.

Information follows a different rule. Users self-manage need-to-know for information they treat as owned. Classification badges may remain. The live information control is the reader list. September’s info object carries that list as a read tree and a write tree. Data has no such trees. September’s data rule is an authority. A principal-facing data read returns a marker.

## The boss grant

It is not your data. It is the King’s data. In another circle, King may be a CEO or a parent. King is the bootstrap role. Helen is the first holder in the running scene.

A boss is anyone with authority to act as a boss for that user: a project boss, a hierarchical boss, an operations or C2 boss, or a parent. There can be many bosses. A person may act as their own boss to self-restrict. A boss needs authority to grant. A boss who grants access does not thereby gain that access.

December wording: the grant is an **authority** from a boss to a user. A **capability** is the seL4 token. Briefing slides and September still often say capability for the grant. That older spelling is a source fact. The programme site says bosses provide tokens to users, and that a tool close to seL4 later translates those tokens into seL4 capabilities. The two words stay apart here. The join comes later.

The site lists the working principles: the catalogue of data may be known; access decisions are made by bosses; there are no other embedded access rules for this data path; users choose the minimum potential information content for the task; users self-impose the most restrictive conditions, including delaying first access; requests and responses are logged; bosses judge the risk–reward balance. Bosses and users are deciding in a changing world. What is inappropriate today may be appropriate tomorrow.

## Guards, trust, and circle size

Requests and access logs are watched. Counter-intelligence, or the equivalent guard in another circle, monitors for inappropriate grants and can step in, including with organisational sanction. Guards also nudge the other way: taking too little risk is a failure too. Guard tooling is closer to fraud detection than to a fixed allow-list.

Trust in this process limits how large a circle can be. Briefing slides say circles should be as large as that trust allows. September’s lab rule is tighter: one IOTA instance, one circle. Sharing across circles can still be done by boss grants. The main loss named on the slides is search and discovery in the other circle.

The site treats data ownership as a poor fit. People can hold responsibility for data without owning it. Honouring metadata cautions is part of that responsibility.

## What September built, and what it deferred

September ADR 0005 minted a bootstrap grant to the first user on the first node, and deferred full BBAC, guards, and revocation graphs. The lab therefore shows a real fail-closed check, not the full socio-technical process. D1–D5 and workspaces are data. Discovery and running a workspace are gated by the grant. A GraphEdit lock is not the access control.

Later paper consulted for this corpus does not discuss this approach. It covers other foundations.

## Open points

The sources do not settle the guard hierarchy, the log format, the metadata schema, a numeric measure of potential information content, or how “all data is available” sits with September’s marker read. The charter still says an authority is what one user gives to another. This note follows the present wording: from a boss to a user. This note does not invent the missing mechanisms.

## Tie-in to Helen and Alice

Helen founds the circle as King and holds **any**. When she admits Alice, D1 and D3 change. Those writes are data mutates. Alice’s later discovery uses D5. None of those objects is Alice’s authored information. Alice may author an information object and manage its need-to-know. She may not treat a data name as a readable document. If Alice runs W1, a boss grant has been skipped. OTP fails closed. Godot shows that denial.
