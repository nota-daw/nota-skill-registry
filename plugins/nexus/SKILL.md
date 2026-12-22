---
name: nexus
description: How to use reFX Nexus in Nota - choosing presets, trimming layers and effects, and using its arpeggiator, with recipes for EDM leads, pianos, plucks and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [presets, edm, rompler, plugin, lead]
targets:
  plugin: { format: VST3, name: "Nexus", vendorUrl: "https://refx.com/nexus/" }
---

# reFX Nexus

## What it is for

A sample-based preset instrument with a large range of paid expansions. The sounds are layered,
wide and processed, ready for EDM, trance, dance-pop and hip-hop. Newer versions add editable
layers and wavetable content.

Choose it for speed when a finished commercial sound is wanted. When the sound must be shaped
to the song, start from Nota Volt or Nota Aurora instead.

**Install:** commercial, from reFX (refx.com) only. It is not in Nota's plug-in store.

## Signal flow

Up to several layers, each with its oscillator or samples, filter and envelope → layer mixer →
master filter → effects → limiter → output. An arpeggiator and a trancegate can sit before and
after the voices.

## Parameters that matter

reFX Nexus has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Layer levels and mutes** — remove what the mix does not need.
- **Master filter cutoff and envelope modifiers** — brightness, attack and release for the
  whole preset.
- **Effect sends: reverb and delay amount.**
- **Arpeggiator and trancegate on/off.**
- **Macros** where the preset has them.

## Recipes

- **Big-room lead:** a lead preset with its sub layer muted, high-pass at 150 Hz,
  `nota-shutter` ducking from the kick.
- **Dance piano:** a bright piano preset, reverb down, `nota-eq-8` with a 2–3 dB cut near 300
  Hz.
- **Trance pluck line:** the preset's arpeggiator off, the pattern written as notes, delay at
  3/16.
- **Hip-hop bell:** a mallet or bell preset an octave up, `nota-vintage` for wear.

## Common mistakes

- **Stacking many full-range presets:** every one has bass, width and reverb. Give each part
  one job.
- **A preset with the arpeggiator on under a written pattern:** the rhythm doubles.
- **Skipping the output level:** presets are loud; pull them to about −12 dBFS peaks.

## What to check

- `describe_device` → `identity.plugin` shows Nexus; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
