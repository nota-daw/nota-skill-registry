---
name: minimal-audio-rift
description: How to use Minimal Audio Rift in Nota - bipolar distortion, tuned feedback and filters, with recipes for growls, metallic drums, vocal textures and moving pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [distortion, sound-design, modulation, bass, plugin]
targets:
  plugin: { format: VST3, name: "Rift", vendorUrl: "https://www.minimal.audio/products/rift" }
---

# Minimal Audio Rift

## What it is for

A bipolar distortion: the positive and negative halves of the wave can be shaped by different
algorithms. A tuned feedback stage, a morphing filter and drawable curve modulators turn simple
sounds into complex ones. Version 2 adds multiband processing.

Choose it for bass music and sound design. `nota-forge` gives feedback and LFO drive per stage
for simpler tasks.

**Install:** commercial, from Minimal Audio (minimal.audio) only. It is not in Nota's plug-in
store.

## Signal flow

Input drive → distortion (one or two algorithms for the two polarities) → feedback (delay tuned
to a pitch) → filter → effects → mix and limiter → output. Curves, followers and MIDI pitch
modulate.

## Parameters that matter

Minimal Audio Rift has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Drive and distortion blend** between the two algorithms.
- **Feedback amount and frequency** — can snap to notes or follow MIDI.
- **Filter type, cutoff and morph.**
- **Macros** — the best automation targets.
- **Mix and output.**

## Recipes

- **Growl from a sine:** strong bipolar drive, feedback tuned to the root, curve 1/4 on the
  filter.
- **Metallic percussion:** short feedback at a high note, mix 30 %.
- **Vocal texture:** light drive, feedback on the fifth, mix 20 %.
- **Moving pad:** slow curve on the blend, filter low, mix 40 %.

## Common mistakes

- **Feedback not tuned to the song:** a constant wrong note.
- **Sub through the distortion:** use the clean low band or split the bass.
- **Limiter hiding overload:** lower the drive until it rarely works.

## What to check

- `describe_device` → `identity.plugin` shows Rift; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
