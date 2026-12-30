---
id: photonics-and-chips
title: Photonics and chips
layer: programme
prerequisites: [technology, computing-pre-history]
conformance_tiers: [paper]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Photonics and chips

> **Concept Primer.** Chips are the physical machines that hold and switch state. Photonics uses light, on a chip or in a fibre, to carry or process that state. CONCRETE needs both the ordinary processor and the specialised devices beside it, including FPGAs and the potential of ternary chips. [Technology](technology.html) already says these devices will change. This note is the present and near-future account of the chips themselves.

[Computing pre-history](computing-pre-history.html) already notes that not every digital device is a general-purpose stored-program computer. ASICs, FPGAs, and GPUs do narrower jobs. Photonics and quantum computing sit further from the everyday picture. This note unpacks the chip and photonics side of that caveat. Quantum computing as hardware stays a separate fact from post-quantum cryptography and from a quantum ontology.

## What a chip is, in ordinary language

A chip is a small piece of material, usually silicon, patterned with switches. Those switches hold a state and change it. A clock usually organises the change: hold, tick, next state.

Most everyday computers still use binary switches: two states, commonly called 0 and 1. That choice is engineering, not a law of nature. It became ordinary because two-state switches were reliable and cheap to make in huge numbers.

A processor runs a program: fetch an instruction, do it, fetch the next. A graphics processor does many similar calculations at once. An ASIC is a chip wired at manufacture for one job. Each of those is a different bargain between flexibility, speed, power, and cost.

## Photonics

Photonics is the use of light. In computing and networking it appears in two related ways.

**Light as a carrier.** Data can travel as pulses of light in a fibre, or in tiny optical paths on a chip. Light can carry many independent channels, and it can move data with less heat than long electrical wires. Silicon photonics builds some of those optical paths on the same kind of wafer used for ordinary chips. A laser makes the light. A modulator writes data onto it. A waveguide guides it. A detector turns it back into an electrical signal.

**Light as a computer.** Some research uses interference of light to do certain calculations, especially the matrix multiplications used in machine learning. That work is not the same as using light to move data. Moving data with light is already common in data centres. Computing with light is still a near-future question.

Photonics does not replace the need for trusted hardware. A photonic link can be tapped, delayed, or spoofed. [Trusted hardware](trusted-hardware.html) and [physical security](physical-security.html) still apply. [DWDM](dwdm.html) is the fibre underlay that puts many light channels on one strand.

## FPGAs

An FPGA is a field-programmable gate array. Unlike an ordinary processor, it is not a fixed chip that runs software instructions one after another. Unlike an ASIC, it is not frozen at manufacture for one job.

An FPGA is a sea of small logic blocks and programmable wires. A configuration file sets those blocks and wires. After that, the chip *is* the circuit that was described. Many parts of that circuit can work at the same time. That is why an FPGA can be fast for a specialised job, and still be changed later by loading a new configuration.

In ordinary terms:

- a processor is a fixed machine that follows a program
- an ASIC is a machine built for one job and left that way
- an FPGA is a machine that can be rewired in the field to become a chosen circuit

CONCRETE may care about FPGAs for prototyping, for specialised checks, or for work that wants hardware speed without waiting for a custom chip. Live SAT solving already records that some papers mention FPGA engines, and that those hardware claims are not yet product architecture. [Trusted hardware](trusted-hardware.html) currently leaves the detailed FPGA story open. This note names the device. It does not freeze a CONCRETE FPGA design.

An FPGA also has a trust story. The configuration file is part of the machine. A node that can be rewired needs to know which circuit it currently is. That join to hardware identity is still open.

## Ternary chips

Binary computing uses two states. Ternary computing uses three. A common balanced form uses −1, 0, and +1.

Three states have some attractive properties. A three-way answer can be less-than, equal, or greater in one step. Balanced ternary handles negative numbers without a separate sign bit. Rounding can be as simple as dropping extra digits. Each ternary digit carries more information than one binary bit.

Ternary machines have been built. They did not become the ordinary computer. Binary won by convention, by manufacturing ease, and by a huge software inheritance. That history does not prove that three-state chips are impossible. It does mean a ternary path would have to earn its place beside a binary world.

Near-future ternary work includes experimental chips and lab circuits that try to hold three reliable states. Those efforts are not yet the ordinary supply of processors. CONCRETE should watch them, because [technology](technology.html) says the near future matters, and because a foundation that assumed only two-state chips would be harder to change later.

Ternary chips are a potential, not a present product rule. This note does not adopt ternary arithmetic as the CONCRETE standard. [Maths](maths.html) still asks for shared standards so a calculation does not depend on which node ran it. If ternary machines join the foundation, that standard would have to say how binary and ternary nodes agree.

## How these devices sit with the node

A [node](node.html) is one computing participant. The product isolation story is [CHERI](cheri.html), [seL4](sel4.html), and a PQC TPM. That story is about trust and isolation. It does not say that every future node must be one kind of binary processor.

A node might later include an FPGA, a photonic link, or another specialised chip. [Hardware identity](hardware-identity.html) would still need to name that hardware. Trusted hardware would still need to ask whether the machine is what it claims.

The lab today is an ordinary computer, labelled as lab. That is a present fact. It is not a claim that CONCRETE’s chips are finished.

## What this note does not settle

Which specialised chips a product node must carry, whether FPGAs belong in the trusted path, whether ternary arithmetic is ever required, and how photonic compute joins ordinary compute are still open. This note does not invent those choices.

## Tie-in to running examples

[Helen and Alice](helen-alice.html) currently shares one laptop. That beat does not yet show an FPGA, a photonic link, or a ternary chip. The genesis duties do not depend on those devices.

[North Sea Drift](north-sea-drift.html) already uses sensors and clocks. A later sensor node might use specialised silicon, an FPGA, or a photonic link. The fused track would still need honest bounds for whatever machine produced the reading.
