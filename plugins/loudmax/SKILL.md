---
name: loudmax
description: How to use the free LoudMax limiter in Nota - two faders for clean loudness, with recipes for quick masters, demos, vocals and live safety and limits of use.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [limiter, loudness, mastering, free, plugin]
targets:
  plugin: { format: VST3, name: "LoudMax", vendorUrl: "https://loudmax.blogspot.com/" }
---

# LoudMax

## What it is for

A free look-ahead limiter by Thomas Mundt with two faders, threshold and output, plus fader
link and inter-sample peak detection. It is transparent at moderate settings and very light on
CPU.

Choose it for a familiar, minimal limiter. `nota-ceiling` adds release, character and loudness
readings.

**Install:** free of charge, but only from Thomas Mundt (loudmax.blogspot.com); its licence
does not allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → threshold with automatic make-up → look-ahead limiter → output ceiling.

## Parameters that matter

LoudMax has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Threshold** — lower is louder.
- **Output** — the ceiling.
- **Fader link** — moves both, so the loudness stays constant while you listen to the limiting.
- **ISP** — inter-sample peak detection.

## Recipes

- **Quick master:** output −1 dB, ISP on, threshold until 2–4 dB of reduction.
- **Demo to compare with releases:** up to 5 dB, not for the final version.
- **Vocal peaks:** threshold for the few loudest words only.
- **Safety while designing sounds:** output −6 dB, threshold at −6 dB.

## Common mistakes

- **More than 6 dB:** pumping and dullness.
- **Reading loudness from the faders:** measure with `nota-level` or `nota-ceiling`.
- **A second limiter after it:** keep one at the end.

## What to check

- `describe_device` → `identity.plugin` shows LoudMax; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
