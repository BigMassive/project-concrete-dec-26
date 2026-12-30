---
id: zeroise
title: Zeroise
layer: node-track
prerequisites: [trusted-hardware, cheri]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Zeroise

> **Concept Primer.** Zeroise clears the secrets that made a node’s hardware this box. A user may invoke it. A trusted hardware module may also invoke it when it suspects tamper. Zeroise might only clear the box, so a user can restart genesis with that node. It might also kill the box, so that hardware cannot hold secrets again. CONCRETE may need both acts. That split still needs to be looked into. Zeroise does not delete the Circle of Trust on the chain.

The spelling in this corpus is **Zeroise**. Power off clears volatile vaults. Exit session drops one principal’s use of a vault. Zeroise is stronger: it clears local secrets. Whether that clearing also ends the life of the box is not yet settled.

Some current notes say Zeroise kills this box. Others say it clears this box and may offer King-making again. Those two readings are not the same. This note keeps both visible until the split is decided.

[Circle of Trust](circle-of-trust.html) already says the chain copy of the circle remains after Zeroise. [Bootstrap authority](bootstrap-authority.html) already says Zeroise clears this box and may offer King-making again. When Identity is configured, King-making still fails while the chain root holds a G. A blank circle is a new instance. [Session](session.html) already places Zeroise beside Esc, Exit session, and power off.

Zeroise links to [trusted hardware](trusted-hardware.html) and to [cryptography](cryptography.html). Trusted hardware asks whether the machine has been tampered with. Cryptography puts keys on that machine. Zeroise is the local act that clears those keys from this box.

## Two possible outcomes

**Just zeroise.** The box loses its local secrets and returns toward a factory-blank local state. A user may then restart the genesis process with that node. The node does not carry the old vault into the new life. If the previous circle still holds G on the chain, that circle is not deleted, and King-making for that same circle still fails while G remains. A blank new instance is a different circle. Hand-me-down hardware depends on this reading: a processor whose local secrets have been cleared may still be fit for another use.

**Kill.** The box is not only cleared. It is ended as a holder of secrets. After a kill, genesis is not restarted on that hardware. Kill may be the right response to a hard tamper, a suspected extraction, or a module that can no longer promise to protect keys. Some hardware security modules already treat a hard tamper as a permanent end of useful life.

These may be two acts, not two names for one act. A user factory reset may need the first. A tamper response may need the second. Or one act may have two grades. This note does not choose. The question needs to be looked into: when Zeroise only clears, when it kills, and whether CONCRETE should keep both words.

## User factory reset

A user may need to factory-reset hardware: a lost laptop, a reassigned node, a box leaving one duty for another, or a machine whose local state is no longer trusted. User Zeroise clears local secrets: vault material, endorsement state held only on this box, and other critical security parameters that would let the next holder act as the previous one.

The circle’s durable names, heads, and grants live on the chain and on content storage. Those facts are not this box. Whether a user reset only zeroises, or may also kill, is part of the open split above.

## A function of trusted hardware modules

Zeroise is also a function of trusted hardware modules, including a PQC TPM and a hardware security module. Those modules hold keys that software must not be able to keep after a suspected breach. Tamper response therefore cannot wait for an operating system to notice. Hardware circuitry watches the module and, on a hard tamper, clears the secrets itself.

Typical triggers include penetration of a tamper envelope, opening of a cover, voltage or temperature outside a safe range, radiation in some designs, and loss of the battery that keeps the watch alive. Soft environmental excursions may hold the module in reset without clearing secrets. Hard tamper zeroises. Whether that hard path only zeroises, or also kills the module, is still open.

Battery-backed memory is a common store for the keys that must be cleared first. Cutting that battery, or crowbarring the memory, can erase a master key quickly. Other stores may be encrypted under that master key, so clearing the master key makes the remaining ciphertext useless. Public material may remain. Secret and private keys must not.

The watch has to stay powered while secrets are present. If the battery that powers tamper detection falls too low, that failure is itself a tamper: the module can no longer promise to clear keys, so it clears them while it still can.

## Sealed, partially evacuated boxes

One physical approach places [CHERI](cheri.html) chips, and the rest of the sensitive node hardware, in a sealed, partially evacuated box. The enclosure holds a pressure different from the air outside. A pressure sensor watches that difference. Drilling, cutting, or opening the seal changes the pressure. That change is suspected tamper.

On suspected tamper, battery-supported circuitry zeroises. The battery keeps the sensors, the watch, and the erase path alive when host power is gone. Software on [seL4](sel4.html) may later report that the box has been zeroised. The clearing itself should not depend on that software still running. Whether that tamper path only zeroises, or also kills the box, is part of the open split above.

A partially evacuated volume is one sensor among others. A conductive mesh, a cover switch, light or motion sensing, and environmental limits can sit in the same envelope. None of them, alone, is trusted hardware. Together they make a quiet opening harder, and they give Zeroise a trigger that does not wait for a person.

Heat is a design constraint. A well-sealed box is harder to cool. The enclosure, the sensors, and the chips have to be designed together.

## What Zeroise is not

Zeroise is not logout. It is not power off. It is not a covering [authority](authority.html). A person without the right to reset a node should not be able to clear its local secrets as a denial of service, and a person with that right should not be able to keep the old keys afterwards. The grant that authorises user Zeroise is still open. If kill is a separate act, the grant that authorises kill is also open.

Zeroise is not a rewrite of the circle. After the box is cleared, G, D1, and the ContentHeads remain where the circle keeps them. A restarted node that still finds G does not become King of a circle that already exists.

## What this note does not settle

The exact user ceremony, the authority that covers user Zeroise, the sensor set, the pressure threshold, and the battery life are still open.

The main open question is the split itself. Zeroise might kill, or it might just zeroise. CONCRETE may need both. That needs to be looked into before live notes that say “kills” and live notes that say “clears” can be brought into one reading.

The current lab beat does not run a sealed evacuated enclosure, a PQC TPM, or CHERI. Lab Zeroise is a labelled stand-in for clearing this box.

## Tie-in to examples

In [Helen-Alice](helen-alice.html), Zeroise clears this box and does not delete the circle on the chain. A second fill of G still fails while that circle remains. The beat does not yet show a tamper-triggered hardware Zeroise, a sealed enclosure, or a decided split between zeroise and kill.

[North Sea Drift](north-sea-drift.html) already depends on machines in harsh places. A node that could be opened without clearing its keys would invent a confidence those machines do not have.

[Manufacturing](manufacturing.html) already moves work across sites. A laptop leaving one organisation’s bench for another needs a factory reset that the next holder can trust. Whether that reset only zeroises, or may also kill, is still open.
