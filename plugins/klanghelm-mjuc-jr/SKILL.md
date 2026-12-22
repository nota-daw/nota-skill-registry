---
name: klanghelm-mjuc-jr
description: How to use the free Klanghelm MJUC jr. in Nota - variable-mu tube compression with two knobs, with recipes for vocals, bass, keys, buses and slow levelling.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, tube, free, vocal, plugin]
targets:
  plugin: { format: VST3, name: "MJUCjr", vendorUrl: "https://klanghelm.com/contents/products/MJUCjr" }
---

# Klanghelm MJUC jr.

## What it is for

A free variable-mu tube compressor, the small sibling of MJUC. Compression and make-up plus a
three-way time switch are all there is. It thickens and rounds with little effort.

Choose it for quick warmth. `nota-compressor` with the opto or glue character followed by a
little `nota-forge` is the built-in way.

**Install:** free of charge, but only from Klanghelm (klanghelm.com); its licence does not
allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → tube gain stage whose ratio grows with level → make-up through the same tube colour →
output.

## Parameters that matter

Klanghelm MJUC jr. has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Compress** — amount.
- **Make-up** — level, and some saturation.
- **Time constants** — fast, slow, and an automatic one.

## Recipes

- **Vocal:** slow or auto, 3–5 dB of reduction.
- **Bass:** fast, 4 dB, then `nota-eq-8` cut at 250 Hz.
- **Electric piano:** auto, 3 dB, make-up a little hot.
- **Drum bus:** fast, 2–3 dB, for a soft, older sound.

## Common mistakes

- **Expecting tight peak control:** it lets transients through. Put a limiter after it if
  needed.
- **Both knobs high:** level jumps by many decibels. Lower the track's output after it.
- **Hidden low-end loss on fast:** compare the bass with bypass.

## What to check

- `describe_device` → `identity.plugin` shows MJUCjr; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
