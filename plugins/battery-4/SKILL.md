---
name: battery-4
description: How to use Native Instruments Battery 4 in Nota - cells, buses and choke groups, with recipes for electronic, hip-hop and layered kits and for tuned percussion.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [drums, sampler, electronic, plugin, hip-hop]
targets:
  plugin: { format: VST3, name: "Battery 4", vendorUrl: "https://www.native-instruments.com/en/products/komplete/drums/battery-4/" }
---

# NI Battery 4

## What it is for

A drum sampler laid out as a matrix of cells. Each cell holds one or more samples with its own
envelope, tuning, filter and effects, and cells feed four buses and a master. It comes with a
large electronic and hip-hop kit library.

Choose it for existing Battery kits or many-layered cells. A Nota Drum Rack gives a separate
device chain per pad, stays in the project and is easier for an agent to edit.

**Install:** commercial, from Native Instruments (native-instruments.com) only. It is not in
Nota's plug-in store.

## Signal flow

MIDI note → cell (sample layers, pitch, envelope, filter, saturation, compression) → bus 1–4
with effects → master with effects → output, or cells to separate outputs.

## Parameters that matter

NI Battery 4 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Cell tune, volume envelope, volume and pan.**
- **Cell and bus saturation, compressor and transient controls.**
- **Voice groups** — the choke setting for open and closed hats.
- **Reverb and delay send** per cell.

## Recipes

- **Techno kit:** kick cell with short envelope and tape saturation, hats in one voice group,
  percussion to a bus with a synced delay.
- **Layered snare:** body, crack and noise in one cell with the noise starting 5–10 ms late.
- **Tuned percussion line:** one tom sample over several cells at scale pitches.
- **Hip-hop kit:** vintage sampling-rate mode on the cells, bus compression 3–4 dB.

## Common mistakes

- **Hats that ring over each other:** put open and closed in one voice group.
- **Processing in the cell, the bus, the master and Nota:** four compressors in a row. Choose
  two places.
- **A long 808 in a cell without note length:** set its envelope to follow the note.

## What to check

- `describe_device` → `identity.plugin` shows Battery 4; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
