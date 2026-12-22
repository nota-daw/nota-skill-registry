---
name: sonible-smart-eq-4
description: How to use sonible smart:EQ 4 in Nota - learned spectral balance and grouped tracks, with recipes for vocals, instrument hierarchy, buses and careful amounts.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, automatic, mixing, plugin, unmasking]
targets:
  plugin: { format: VST3, name: "smartEQ4", vendorUrl: "https://www.sonible.com/products/smarteq4/" }
---

# sonible smart:EQ 4

## What it is for

An equalizer with an adaptive filter that learns a track's spectrum and corrects it toward a
balanced profile, plus ordinary EQ bands. Instances can be grouped so that tracks give way to
each other by priority.

Choose it when many tracks need quick balancing. `nota-eq-8` is the direct manual tool, and
`nota-dynamic-eq` with a key does priority ducking for one pair.

**Install:** commercial, from sonible (sonible.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → smart filter (learned curve times its weighting) → manual bands, static or dynamic →
output gain. In a group, layers from front to back set who gives way.

## Parameters that matter

sonible smart:EQ 4 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Smart filter weighting** — 0 is off, 100 the full correction.
- **Profile** — speech, instruments, buses or a reference.
- **Smart filter range and width** — where and how finely it acts.
- **Manual band gain, frequency and Q.**
- **Group layer** — front, middle or back.

## Recipes

- **Vocal:** vocal profile, learn on a full phrase, weighting 40–60, then a high shelf by hand.
- **Busy pop mix:** group of vocal (front), guitars and keys (middle), pads (back).
- **Bus tone:** weighting 20–30 with a genre profile.
- **Room recording of speech:** weighting 60, high-pass 90 Hz, `nota-shutter` before it.

## Common mistakes

- **Learning during silence or an intro:** learn on the densest part.
- **Weighting at 100:** all tracks take on the same tone.
- **Learning from an agent without the window:** ask the user to press learn. Weighting and
  bands can be automated afterwards.

## What to check

- `describe_device` → `identity.plugin` shows smartEQ4; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
