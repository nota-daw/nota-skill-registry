---
name: sir-standardclip
description: How to use SIR StandardCLIP in Nota - soft and hard clipping with a clear scope, with recipes for drum peaks, 808s, masters before a limiter and safe oversampling.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [clipper, loudness, drums, mastering, plugin]
targets:
  plugin: { format: VST3, name: "StandardCLIP", vendorUrl: "https://www.siraudiotools.com/product.php?id=standardclip" }
---

# SIR StandardCLIP

## What it is for

A clipper with a scrolling waveform display. Clipping shaves short peaks without the release
movement of a limiter, so drums stay loud and sharp. It is widely used before the final
limiter.

Choose it for the display and its soft-clip shape. `nota-forge` with a clipping stage is the
built-in route, and `peakeater` in Nota's plug-in store is an open-source clipper.

**Install:** commercial, from SIR Audio Tools (siraudiotools.com) only. It is not in Nota's
plug-in store.

## Signal flow

Input gain → clip curve at the threshold (hard, soft classic, soft pro) with oversampling →
output gain.

## Parameters that matter

SIR StandardCLIP has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Input gain and clip level.**
- **Mode** — hard or soft, and the soft-clip percentage.
- **Oversampling and filter type.**
- **Output gain** and the link between input and output.

## Recipes

- **Drum bus:** hard, 2–3 dB off the snare and kick peaks.
- **808:** soft, 4–6 dB for harmonics that small speakers reproduce.
- **Master:** 1–2 dB before `nota-ceiling`, 8x oversampling.
- **Kick alone:** hard, 3 dB, so that the kick is loud with low peaks.

## Common mistakes

- **Clipping sustained pads or vocals:** the distortion is constant and audible.
- **No oversampling on bright material:** harsh aliasing.
- **Clipping after the limiter:** true peaks return. Keep the limiter last.

## What to check

- `describe_device` → `identity.plugin` shows StandardCLIP; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Only transients should touch the line in the display.
