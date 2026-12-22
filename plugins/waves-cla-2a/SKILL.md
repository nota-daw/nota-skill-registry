---
name: waves-cla-2a
description: How to use Waves CLA-2A in Nota - slow optical levelling with two knobs, with recipes for vocals, bass, acoustic guitar, pads and serial compression.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, opto, vocal, bass, plugin]
targets:
  plugin: { format: VST3, name: "CLA-2A Stereo", vendorUrl: "https://www.waves.com/plugins/cla-2a-compressor-limiter" }
---

# Waves CLA-2A

## What it is for

A model of the tube optical leveling amplifier. Its attack is about 10 ms and its release has
two phases that depend on the material, so it rides level smoothly. It suits vocals, bass and
sustained parts.

Choose it for that smooth motion. `nota-compressor` with the opto character does it in Nota.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → optical gain cell driven by peak reduction → tube gain make-up → output. A
high-frequency control makes the detector more sensitive to treble.

## Parameters that matter

Waves CLA-2A has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Peak reduction** — the amount.
- **Gain** — make-up.
- **Compress or limit** — around 3:1 or much steeper.
- **High-frequency (flat to hi-freq)** — more reaction to sibilants.
- **Analog noise and mix.**

## Recipes

- **Vocal after a fast compressor:** 2–4 dB, compress mode.
- **Bass guitar:** 4–6 dB, even level from note to note.
- **Acoustic guitar:** 2–3 dB, detector towards highs so that strums settle.
- **Pads or organ:** limit mode, 2 dB, to stay behind a vocal.

## Common mistakes

- **On snare and kick for punch:** it is too slow.
- **Over 10 dB of reduction:** the sound gets dull and late. Share the work with another
  compressor.
- **Copying knob values from a tutorial:** they depend on input level. Watch gain reduction
  instead.

## What to check

- `describe_device` → `identity.plugin` shows CLA-2A Stereo; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
