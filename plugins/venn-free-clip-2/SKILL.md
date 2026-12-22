---
name: venn-free-clip-2
description: How to use the free Venn Audio Free Clip 2 in Nota - choosing a clip shape and ceiling, with recipes for drum peaks, bass drive, parallel dirt and pre-limiter clipping.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [clipper, loudness, drums, free, plugin]
targets:
  plugin: { format: VST3, name: "Free Clip 2", vendorUrl: "https://www.vennaudio.com/free-clip" }
---

# Venn Audio Free Clip 2

## What it is for

A free, simple clipper with several curve shapes from hard to very soft, a movable ceiling and
oversampling. It gives a mix headroom by trimming peaks.

Choose it for no-cost peak control that you can see. In Nota's plug-in store `peakeater` does
the same as open source; `nota-forge` can clip and shape.

**Install:** free of charge, but only from Venn Audio (vennaudio.com); its licence does not
allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input gain → waveshaper at the ceiling (hard, quintic, cubic, tangent and similar shapes) with
oversampling → output gain.

## Parameters that matter

Venn Audio Free Clip 2 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Ceiling** — the line that peaks cannot cross.
- **Shape** — hard is clean until it clips; softer ones colour earlier.
- **Input and output gain.**
- **Oversampling.**

## Recipes

- **Drum bus:** hard, ceiling 2–3 dB below the peaks.
- **Bass drive:** a softer shape, input +6 dB, output matched.
- **Before the limiter:** hard or quintic, 1–2 dB, 4x oversampling or more.
- **Parallel dirt:** soft shape, input +12 dB, on a return with high-pass at 200 Hz.

## Common mistakes

- **Soft shape and "only peaks":** soft curves change everything below the ceiling as well.
- **Peaks above the ceiling with oversampling:** filters overshoot slightly. A limiter has to
  follow.
- **Clipping each track, bus and master by 3 dB:** the sum is flat.

## What to check

- `describe_device` → `identity.plugin` shows Free Clip 2; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
