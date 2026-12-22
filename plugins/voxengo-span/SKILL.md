---
name: voxengo-span
description: How to use the free Voxengo SPAN in Nota - spectrum setup, slope and solo by frequency, with recipes for checking low end, harshness, references and mid/side.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [analyzer, spectrum, metering, free, plugin]
targets:
  plugin: { format: VST3, name: "SPAN", vendorUrl: "https://www.voxengo.com/product/span/" }
---

# Voxengo SPAN

## What it is for

A free real-time spectrum analyzer with level statistics, correlation and mid/side views. It
shows balance problems that a room or headphones hide.

Choose it when the user knows it. `nota-lens` gives a spectrum, bands and peaks as numbers an
agent can read; a hosted analyzer's picture cannot be read by an agent.

**Install:** free of charge, but only from Voxengo (voxengo.com); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → FFT analysis with block size, averaging, slope and smoothing → display; audio passes
unchanged. Holding a key and dragging in the display listens to one region.

## Parameters that matter

Voxengo SPAN has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Block size** — larger resolves bass better.
- **Slope** — 4.5 dB per octave makes a balanced mix look level.
- **Average time and smoothing.**
- **Underlay** — a second, slower or maximum curve.
- **Channel routing** — stereo or mid/side.

## Recipes

- **Low end:** block 8192, slope 4.5, compare kick and bass peaks: one of them should lead.
- **Reference:** the same settings on a released track, matched in loudness.
- **Side check:** mid/side view; the side below 120 Hz should be nearly empty.
- **Harsh spot:** listen to 2–5 kHz in narrow regions and cut with `nota-eq-8`.

## Common mistakes

- **Mixing toward a straight line:** genres differ and a mix is not a noise test.
- **Fast settings for balance decisions:** average over seconds.
- **Before the last processor:** put it at the end.

## What to check

- `describe_device` → `identity.plugin` shows SPAN; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- An agent should take its measurements from `nota-lens`, not from this display.
