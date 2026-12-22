---
name: orilriver
description: How to use the free OrilRiver reverb in Nota - early reflection types and tail styles with EQ, with recipes for rooms, vocals, halls, drums and depth.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [reverb, room, free, mixing, plugin]
targets:
  plugin: { format: VST3, name: "OrilRiver", vendorUrl: "https://www.kvraudio.com/product/orilriver-by-denis-tihanov" }
---

# OrilRiver

## What it is for

A free algorithmic stereo reverb by Denis Tihanov with a choice of early reflection patterns,
several tail types, diffusion, damping and a three-band equalizer. It is flexible and light on
CPU.

Choose it when a project shared with others needs a free reverb. `nota-reverb` has the same
control set and named parameters.

**Install:** free, from Denis Tihanov through its KVR Audio page. It is not in Nota's plug-in
store.

## Signal flow

Input → pre-delay → early reflections (type, size, width) and late tail (type, length,
diffusion, modulation) mixed by level → damping and EQ → dry and wet.

## Parameters that matter

OrilRiver has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Reverb length and room size.**
- **Early and tail level** — distance.
- **Pre-delay.**
- **Low and high damping; EQ gains.**
- **Dry and wet, width.**

## Recipes

- **Small room:** early high, tail low, 0.5 s.
- **Vocal:** tail 1.8 s, pre-delay 30 ms, highs damped, low EQ −6 dB.
- **Hall:** size large, 2.8 s, early low.
- **Percussion depth:** tail only at 1 s, very low level.

## Common mistakes

- **Dry level up on a send:** switch it off there.
- **Beta builds on a deadline:** use a stable version, or `nota-reverb`.
- **Too much early level in stereo parts:** colouration. Lower it first.

## What to check

- `describe_device` → `identity.plugin` shows OrilRiver; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
