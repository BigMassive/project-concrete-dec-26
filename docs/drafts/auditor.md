---
id: auditor
title: Auditor
layer: programme
prerequisites: [risk, distributed-security]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Auditor

> **Concept Primer.** An auditor watches for harm that comes from inside a circle: people who already have access. **Insider threat** is the malicious case. **Insider risk** is the wider case, including carelessness, compromised accounts, and honest mistakes. CONCRETE is honest that an auditor could read something. Socio-technical practice then says exactly how that reading happens. Several auditor groups check each other. Who guards the guards is part of the design, not an afterthought.

An outsider has to break in. An insider is already in. That is why insider harm is hard. The person may hold a real [authority](authority.html). The login may be genuine. The act may still be wrong.

## Insider threat and insider risk

Insider threat is intentional harm by someone with authorised access: theft, sabotage, leaking, or quiet misuse of a grant.

Insider risk is broader. A tired operator copies a file to the wrong place. A shared PIN lets the wrong person sit down. A well-meant shortcut widens a reader list. A compromised laptop acts as the user. Most insider events are not master crimes. They are still harm.

An auditor who only hunts villains will miss the ordinary failures. An auditor who treats every mistake as a crime will destroy trust. The two readings have to stay apart.

## Honesty about reading

If a recovery wrap exists, an auditor could open a locked object. CONCRETE should say that plainly. A silent wrap, or a claim that nobody can ever read, would be a ghost in the machine.

Honesty is not a licence to browse. The same honesty requires a published practice: who may ask, who must authorise, what may be opened, what is logged, and what the person whose object was opened is later told.

[ML-KEM](ml-kem.html) can give an auditor group a recovery wrap. That wrap is a tool. It is not the practice.

## How a reading may happen

A candidate practice is that an auditor does not open a locked object alone. The auditor may need a judge, holding a special judge-like authority, to authorise that reading. The judge is not King. The judge does not become the reader of every object. The judge authorises this investigation, for this object, for this reason, for this span of time.

That judge-like authority is a grant. It is still an authority in the CONCRETE sense: one user, or one office, giving another a bounded permission. It is not a seL4 capability. The ceremony, the appointment of judges, and the record of the authorisation are still open. This note does not invent the court.

A reading without that authorisation should fail closed, in the same spirit as any other act on the critical path.

## Who guards the guards

One auditor office is itself insider risk. CONCRETE will probably need multiple groups of auditors, all checking each other. One group watches ordinary insider risk. Another group watches the first group’s readings, wraps, and logs. A further group, or a judge, can be called when the watchers disagree.

[Distributed security](distributed-security.html) already asks who guards the sensors. The same question applies here. Split keys, dual control, recorded reasons, and mutual watch are candidate answers. The number of groups, and the rule that stops one group from watching only itself, are still open.

The auditor is not King. A boss who grants access does not thereby gain that access. Seeing a log is not the same as holding the user’s keys.

Monitoring has a human cost. Watching everyone, all the time, in the most invasive way, can itself be harm. The watch should match the risk: data movement and grants, not a secret life-log of every person.

## What the auditor watches

CONCRETE can leave a trail: who asked, which grant covered the act, which object was opened, which voucher paid, which node was used. That trail is useful only if someone is allowed to read it, and only if the reading itself is granted and logged.

The auditor looks for patterns, not only single acts. A download can be ordinary. A download of a tight object, by a person who does not usually touch it, sent onward, is a different fact. Guards already sit near boss-based access control. The auditor is the longer watch: trends, repeats, and cases that need a formal look.

## What this note does not settle

The appointment of auditor groups, the judge-like authority, the wrap policy, the log format, and the escalation path are still open. This note names the role, the honesty duty, and the need for mutual watch. It does not invent the office.

## Tie-in to running examples

[Helen and Alice](helen-alice.html) has no auditor in the current example. A refused mutate is a visible control. It is not yet an audit trail.

[Manufacturing](manufacturing.html) already spans several organisations. Insider risk there includes a contractor, a former member, and a careless export, not only a spy. Several auditor groups, checking each other, fit a world of several Circles of Trust.

[Running examples](running-examples.html) already names Healthcare as a backdrop for ethical implications. An auditor in that world would have to watch access to care records without turning care into surveillance. A judge-like authorisation, if used, would have to sit with that ethical limit.
