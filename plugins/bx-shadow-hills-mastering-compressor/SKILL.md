---
name: bx-shadow-hills-mastering-compressor
description: How to use the Shadow Hills Mastering Compressor in Nota - optical then VCA stages and transformer tones, with recipes for masters, mix bus, drums and vocals.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, mastering, opto, vca, plugin]
targets:
  plugin: { format: VST3, name: "Shadow Hills Mastering Compressor", vendorUrl: "https://www.plugin-alliance.com/products/mastering-compressor" }
---

# Shadow Hills Mastering Compressor

## What it is for

Brainworx's model of a two-stage mastering compressor: a slow optical compressor, then a
discrete VCA compressor, then selectable output transformers in nickel, iron or steel. Small
amounts in both stages give density without obvious compression.

Choose it as a tone piece on a master. Two instances of `nota-compressor`, opto then glue,
repeat the structure without the transformers.

**Install:** commercial, from Plugin Alliance (plugin-alliance.com) only. It is not in Nota's
plug-in store.

## Signal flow

Input → optical stage (threshold, gain) → discrete VCA stage (threshold, ratio, attack,
release, gain) → transformer → output. Each stage and the whole unit can be bypassed; channels
link or work separately.

## Parameters that matter

Shadow Hills Mastering Compressor has no adapter profile in Nota yet. Find each control below
by name in the list `describe_device` returns and address it by its stable id; exact names can
differ between versions. What the plug-in does not expose is set in its own editor.

- **Optical threshold and gain.**
- **Discrete threshold, ratio, attack, recover and gain.**
- **Transformer** — nickel clean, iron fuller, steel most coloured.
- **Side-chain filter, mix and headroom** in the software.

## Recipes

- **Master:** optical 1 dB, discrete 2:1 with attack 30 ms and 1 dB, nickel.
- **Rock mix bus:** optical 1–2 dB, discrete 4:1 for 2 dB, iron.
- **Drum bus:** optical off, discrete 6:1, attack 10 ms, recover 0.1 s, steel.
- **Lead vocal:** optical only, 3–4 dB.

## Common mistakes

- **Both stages above 3 dB on a master:** audible flattening.
- **Forgetting the unlinked mode:** the stereo image shifts when channels are not linked.
- **Choosing the transformer at different levels:** match loudness for each.

## What to check

- `describe_device` → `identity.plugin` shows Shadow Hills Mastering Compressor; `notes` says
  no adapter profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
