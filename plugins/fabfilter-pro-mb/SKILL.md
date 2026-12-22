---
name: fabfilter-pro-mb
description: How to use FabFilter Pro-MB in Nota - free-floating bands that compress or expand, with recipes for low-end control, de-essing, transient life and mastering.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [multiband, compressor, expander, mastering, plugin]
targets:
  plugin: { format: VST3, name: "FabFilter Pro-MB", vendorUrl: "https://www.fabfilter.com/products/pro-mb-multiband-compressor-plug-in" }
---

# FabFilter Pro-MB

## What it is for

A multiband compressor and expander where bands exist only where you place them. The rest of
the spectrum passes untouched. Its dynamic phase mode avoids both crossover phase shifts at
rest and heavy latency.

Choose it for wide dynamic ranges, such as controlling all lows below 120 Hz. For narrow areas
`nota-dynamic-eq` is better, and Nota Prism does three-band upward and downward compression.

**Install:** commercial, from FabFilter (fabfilter.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → up to six bands at chosen crossovers → per band: detector (own, other band or external
side-chain) → compression or expansion within the range → band output → sum → output.

## Parameters that matter

FabFilter Pro-MB has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Band low and high crossover, and slope.**
- **Band threshold and range** — negative range compresses, positive with expansion mode opens.
- **Band attack, release, ratio, knee and level.**
- **Side-chain source and stereo linking per band.**
- **Processing mode and overall mix.**

## Recipes

- **Steady low end:** band below 120 Hz, range −4 dB, 3:1, attack 20 ms, release 120 ms.
- **De-esser:** band 5–9 kHz, range −6 dB, attack 1 ms, release 40 ms.
- **Livelier drums:** band above 3 kHz in expand mode, range +3 dB, fast attack.
- **Master:** one band 150–500 Hz, range −1.5 dB, slow, to clear crowded choruses.

## Common mistakes

- **Covering the whole spectrum with bands by habit:** one or two is normal.
- **Range larger than needed:** set the limit first and then the threshold.
- **Bass attack too short:** distortion on low notes.

## What to check

- `describe_device` → `identity.plugin` shows FabFilter Pro-MB; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
