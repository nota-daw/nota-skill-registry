---
name: cymatics-origin
description: How to use the free Cymatics Origin in Nota - resample, tape saturation, noise, movement and chorus, with recipes for lo-fi melodies, trap loops, vocals and keys.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [lo-fi, tape, free, hip-hop, plugin]
targets:
  plugin: { format: VST3, name: "Origin", vendorUrl: "https://cymatics.fm/products/origin-plugin-ad" }
---

# Cymatics Origin

## What it is for

A free lo-fi effect for making clean samples sound as if they came from old tape. One main
resampling control with two filters gives an underwater tone, and four more add saturation,
noise, movement (wow and flutter) and chorus.

Choose it for one-knob results on a melody. `nota-vintage` together with `nota-chorus` and
`nota-crush` does the same with separate controls.

**Install:** free of charge, but only from Cymatics (cymatics.fm); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → resampler with filter → tape saturation → movement (pitch drift) → chorus → noise →
output.

## Parameters that matter

Cymatics Origin has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Resampler amount and filter choice** — the main tone.
- **Tape saturation.**
- **Movement** — pitch instability.
- **Noise and chorus amounts.**

## Recipes

- **Lo-fi piano:** resampler 40 %, movement 25 %, noise low.
- **Trap melody:** resampler 25 %, saturation 30 %, chorus 20 %, `nota-reverb` after it.
- **Background vocals:** chorus 40 %, movement low.
- **Breakdown:** automate the resampler from 0 to 70 % over 4 bars and cut back at the drop.

## Common mistakes

- **Movement on several melodic layers:** their pitch drifts apart. Process the bus instead.
- **Noise left on at the end of the song:** fade it.
- **Confusing the name:** several plug-ins are called Origin. Check the vendor.

## What to check

- `describe_device` → `identity.plugin` shows Origin; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
