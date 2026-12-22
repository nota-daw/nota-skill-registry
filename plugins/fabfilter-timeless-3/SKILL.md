---
name: fabfilter-timeless-3
description: How to use FabFilter Timeless 3 in Nota - multi-tap delay with filters and modulation, with recipes for dub, stereo rhythm, chorus-like widening, reverse and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [delay, modulation, filter, sound-design, plugin]
targets:
  plugin: { format: VST3, name: "FabFilter Timeless 3", vendorUrl: "https://www.fabfilter.com/products/timeless-3-delay-plug-in" }
---

# FabFilter Timeless 3

## What it is for

A tape-style delay with up to sixteen taps, six filters in the feedback path, drive, lo-fi,
diffusion, dynamics and pitch effects, plus drag-and-drop modulation. It covers simple echoes
and moving textures.

Choose it for echoes that change as they repeat. `nota-delay` followed by `nota-auto-filter` on
a return covers the simple cases.

**Install:** commercial, from FabFilter (fabfilter.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → delay lines left and right with taps (stretch or tape behaviour) → effects (drive,
lo-fi, diffuse, dynamics, pitch) → filters → feedback and cross-feedback → wet and dry.

## Parameters that matter

FabFilter Timeless 3 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Delay time left and right, sync and link.**
- **Feedback and cross-feedback.**
- **Filter frequency, peak and pan.**
- **Drive, diffuse, lo-fi, pitch.**
- **Wet and dry levels; time mode (stretch or tape).**

## Recipes

- **Dub siren echo:** tape mode, 3/16, feedback 70 %, band-pass moving slowly with an LFO.
- **Stereo rhythm:** left 1/8, right 1/8 dotted, cross-feedback 30 %.
- **Chorus-like width:** 12 and 18 ms, slow LFO on time, low feedback.
- **Cloud pad:** diffuse high, pitch +12 in the loop, feedback 50 %.

## Common mistakes

- **Automating time in tape mode by accident:** the repeats glide in pitch. Use stretch mode.
- **Resonant filters with high feedback:** self-oscillation.
- **Wet and dry both full on a send:** turn dry off.

## What to check

- `describe_device` → `identity.plugin` shows FabFilter Timeless 3; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
