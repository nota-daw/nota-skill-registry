---
name: addictive-drums-2
description: How to use XLN Addictive Drums 2 in Nota - kit pieces, built-in processing and grooves, with recipes for tight pop, indie, heavy rock and processed drums.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [drums, acoustic, plugin, pop, rock]
targets:
  plugin: { format: VST3, name: "Addictive Drums 2", vendorUrl: "https://www.xlnaudio.com/products/addictive_drums_2" }
---

# XLN Addictive Drums 2

## What it is for

An acoustic drum instrument known for a tight, mix-ready sound and quick shaping: every kit
piece has pitch, envelope, filter, EQ, compression, saturation and transient controls. Kits are
sold as separate packs.

Choose it for controlled, modern acoustic drums or processed hybrids. For electronic kits use
Nota Rhythm; for full microphone-level realism, Superior Drummer 3.

**Install:** commercial, from XLN Audio (xlnaudio.com) only. It is not in Nota's plug-in store.

## Signal flow

MIDI note → kit piece with its pitch, envelope and channel effects → overhead, room and bus
channels → two delay or reverb units → master → stereo or separate outputs.

## Parameters that matter

XLN Addictive Drums 2 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Kit piece pitch, volume envelope and level.**
- **Overhead and room level** — the balance of tight and big.
- **Per-channel compressor, EQ, tape and transient controls.**
- **Reverb 1 and 2 send.**
- **Beat transform controls** — offbeat, throw and velocity changes to a groove.

## Recipes

- **Tight pop:** overheads down 4 dB, rooms almost off, snare envelope shortened, short plate
  reverb on the snare only.
- **Indie room:** room channel up with heavy compression, tape on the bus, kick pitch down 1–2
  semitones.
- **Heavy rock:** kick with a little 60 Hz and 4 kHz, snare layered with a second sample, bus
  saturation, `nota-forge` in parallel.
- **Processed loop:** filter on the room mic only, `nota-crush` on the output at 20 % mix.

## Common mistakes

- **Separate outputs chosen but not routed:** kit pieces go missing. Check the routing in the
  plug-in.
- **Transient, compressor and saturation all high:** the drum gets small and clicky.
- **Identical left and right hits:** alternate velocities by 5–15.

## What to check

- `describe_device` → `identity.plugin` shows Addictive Drums 2; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
