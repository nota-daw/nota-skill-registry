---
name: tritik-krush
description: How to use the free Tritik Krush in Nota - bit and rate reduction with drive, filter and LFO, with recipes for drums, synths, vocals, chiptune and risers.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [bitcrusher, lo-fi, free, modulation, plugin]
targets:
  plugin: { format: VST3, name: "Krush", vendorUrl: "https://www.tritik.com/product/krush/" }
---

# Tritik Krush

## What it is for

A free bit crusher and downsampler with drive, a resonant filter modelled on analog circuits
and an LFO that can move everything.

Choose it for its modulation in one place. `nota-crush` has bits, rate, jitter, drive and
anti-alias in named parameters, and `nota-auto-filter` adds the filter.

**Install:** free of charge, but only from Tritik (tritik.com); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → drive → crush (bits) and downsample → low-pass or high-pass filter → dry/wet → output.
The LFO, free or synced, has an amount for each control.

## Parameters that matter

Tritik Krush has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Drive, crush, downsample.**
- **Filter type, cutoff and resonance.**
- **LFO rate, shape and the amount per control.**
- **Dry/wet and output.**

## Recipes

- **12-bit drums:** crush to about 12 bits, downsample slightly, mix 60 %.
- **Chiptune lead:** crush to 4–6 bits on a square wave, filter open.
- **Rhythmic synth:** LFO 1/16 on downsample, mix 30 %.
- **Riser:** automate downsample upward over 4 bars while the filter opens.

## Common mistakes

- **Crushing reverb tails:** quiet signals become gated noise. Crush before the reverb.
- **Harsh fold-back highs left in:** low-pass after it.
- **Full wet on bass:** the fundamental gets unstable.

## What to check

- `describe_device` → `identity.plugin` shows Krush; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
