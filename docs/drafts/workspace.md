---
id: workspace
title: Workspace
layer: objects
prerequisites: [data-object, info-object]
conformance_tiers: [slice]
lean4_modules: []
example_scene: helen-alice
stability: candidate
---

# Workspace

> **Concept Primer.** A workspace links data inputs, outputs, and processes. It is the subject of an [authority](authority.html). A person may run or change a workspace only when a covering authority stands. The picture of the workspace is not the authority record.

A workspace is how work is laid out. It names what comes in, what is done, and what comes out. In the lab that layout is a graph: blocks, wires, and positions. The graph is [data](data-object.html). The title a person sees is [information](info-object.html), Wendy-linked to that data. Discovery finds the title by walking from G.

The layout can be saved so the scene can be rebuilt. Saving a layout does not mint a new grant. Unlocking a box on the picture does not add a verb. Editing the graph in a way that would widen an authority is refused on the node.

## Inputs, processes, and outputs

A workspace is more than a window. It is a named arrangement of:

- **inputs**, the data or information the work may read
- **processes**, the acts the workspace is allowed to start
- **outputs**, the objects the work writes, including new information and Wendy-links

Those three stay distinct. An input a person cannot read does not become readable because it appears on a graph. An output is a new commit under a name, not a scribble on the picture. A process runs only if the seated principal holds a covering authority for that workspace.

W0, W1, and W2 in the genesis scene are workspaces. W0 founds the circle. W1 introduces a user. W2 writes information and Wendy-links. Home, after login, is the launcher that lists the workspaces a person may run.

## The subject of an authority

Most ordinary authorities in that scene point at a workspace. Running that workspace is the act the grant covers. Alice may run W2 because she was granted that workspace. She may not run W1, because she has no covering authority for W1. The denial is the missing grant. It is not a special lock drawn on W1.

Helen can run W1 because she holds the bootstrap authority **any**. She does not run it because W1 looks unlocked.

[Authority](authority.html) is the grant one user gives another. A [capability](capability.html) is the seL4 token the machine honours. A workspace is the thing many of those grants are about. The check sits on the node, fail closed. GraphEdit is how a holder runs a workspace they can already access. The picture is not the access control.

A leaked workspace name is an authority question. Data has no reader list. A principal-facing data read returns a marker. Seeing that a workspace exists is not the same as being allowed to run it.

## What this note does not settle

The product shape of a workspace, beyond the lab graph and title, is still open. A later workspace may be a different picture. The rule stays: inputs, processes, and outputs, under a covering authority.

## Tie-in to running examples

In [Helen and Alice](helen-alice.html), Helen runs W0 and W1. Alice, after login, runs W2. If Alice runs W1, a covering authority has been skipped. The node refuses. Godot shows that refusal.

[Manufacturing](manufacturing.html) will need workspaces that span organisations. A shared layout across Circles of Trust still needs a covering grant on each circle. The picture of the work is not the grant.
