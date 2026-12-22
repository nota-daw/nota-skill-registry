---
name: izotope-ozone-11
description: How to use iZotope Ozone 11 in Nota - Master Assistant and modules in a sensible order, with recipes for streaming masters, EDM, mix fixes and vocal balance.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [mastering, assistant, limiter, multiband, plugin]
targets:
  plugin: { format: VST3, name: "Ozone 11", vendorUrl: "https://izotope.com/products/ozone-advanced" }
---

# iZotope Ozone 11

## What it is for

A mastering suite: EQ, dynamic EQ, multiband dynamics, exciter, imager, clarity, stabilizer,
impact, low-end focus, vintage modules, Master Rebalance and the Maximizer, with an assistant
that proposes a chain against a target.

Choose it for all of mastering in one window or for Master Rebalance. With Nota's own devices:
`nota-eq-8`, `nota-compressor`, `nota-utility`, `nota-ceiling`.

**Install:** commercial, from iZotope (izotope.com). Ozone 12 is the current version; this
skill targets Ozone 11. Editions differ in modules. It is not in Nota's plug-in store.

## Signal flow

Input gain → modules in the chosen order → Maximizer last → output gain and dither. Most
modules work by band and on mid/side or transient/sustain in the higher editions.

## Parameters that matter

iZotope Ozone 11 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Module on/off and amount or mix.**
- **Maximizer threshold, ceiling, character and mode (IRC).**
- **EQ band gains; dynamics thresholds.**
- **Imager width per band; exciter amount per band.**
- **Input and output gain.**

## Recipes

- **Streaming:** assistant on the loudest part, EQ gains halved, ceiling −1 dB true peak, −12
  to −9 LUFS.
- **EDM:** low-end focus with punch, dynamics on low band 2 dB, Maximizer 3–4 dB.
- **Quiet vocal in a finished stereo mix:** Master Rebalance +1 dB vocal, no more.
- **Dull mix:** clarity 20–30 % or exciter only above 8 kHz.

## Common mistakes

- **Assistant result used unchanged:** treat it as a second opinion.
- **Starting the assistant from an agent:** it runs only in the window, with the user.
- **Imager on lows:** keep the band under 150 Hz at zero or narrower.
- **Ozone followed by another limiter:** double limiting.

## What to check

- `describe_device` → `identity.plugin` shows Ozone 11; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Integrated loudness, true peak and level-matched bypass over the whole song.
