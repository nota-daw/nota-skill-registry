---
name: bx-console-ssl-4000-e
description: How to use bx_console SSL 4000 E in Nota - a modelled 1980s console channel with channel variation, with recipes for punchy drums, rock vocals, bass and guitars.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [channel-strip, analog, mixing, plugin, drums]
targets:
  plugin: { format: VST3, name: "bx_console SSL 4000 E", vendorUrl: "https://www.plugin-alliance.com/products/bx_console-ssl-4000-e" }
---

# bx_console SSL 4000 E

## What it is for

Brainworx's component model of an SSL 4000 E channel: aggressive EQ, fast VCA compressor and
expander or gate, harmonic distortion and noise, with 72 slightly different channels. It gives
rock, pop and hip-hop mixes a forward, punchy tone.

Choose it for colour from the console itself. For clean processing with the same sections, use
`nota-eq-8`, `nota-compressor` and `nota-shutter`.

**Install:** commercial, from Plugin Alliance (plugin-alliance.com) only. It is not in Nota's
plug-in store.

## Signal flow

Input gain → filters → dynamics (compressor and expander or gate) and EQ in switchable order →
THD and noise → output fader. Side-chain filters are available for the dynamics.

## Parameters that matter

bx_console SSL 4000 E has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **EQ gains and frequencies, with the black or brown EQ type** — brown is wider and softer,
  black tighter.
- **Compressor threshold, ratio, release and mix.**
- **Expander or gate threshold, range and release.**
- **THD level and noise (V-gain).**
- **Channel number** — a different one on each track.

## Recipes

- **Kick:** +4 dB at 60 Hz, −5 dB at 350 Hz, +5 dB at 4 kHz, 4:1 slow attack.
- **Rock vocal:** black EQ, +4 dB at 8 kHz, 6:1 with 6 dB of reduction, mix 70 %.
- **Drum bus:** 2:1, 2 dB of reduction, THD slightly up.
- **Whole mix through the console:** one instance per track, varied channel numbers, noise off.

## Common mistakes

- **Noise left on across 40 tracks:** audible hiss in quiet parts. Turn V-gain off.
- **Copying one channel number to a stereo pair of tracks and the rest:** no benefit from the
  variation.
- **Big boosts without trimming the output:** louder seems better. Match levels.

## What to check

- `describe_device` → `identity.plugin` shows bx_console SSL 4000 E; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
