---
name: kazrog-kclip-3
description: How to use Kazrog KClip 3 in Nota - eight clipping modes, multiband and mid/side, with recipes for loud masters, guitars, drums and bass and for clean results.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [clipper, mastering, loudness, multiband, plugin]
targets:
  plugin: { format: VST3, name: "KClip 3", vendorUrl: "https://kazrog.com/products/kclip-3" }
---

# Kazrog KClip 3

## What it is for

A mastering clipper with several modes from transparent to tube, tape and germanium style,
optional multiband and mid/side operation, high oversampling and loudness metering.

Choose it for final loudness when a colour is wanted from the clipper. For limiting and
metering `nota-ceiling` follows it.

**Install:** commercial, from Kazrog (kazrog.com) only. It is not in Nota's plug-in store.

## Signal flow

Input gain → optional band split → clipping mode with softness → band levels → ceiling →
output.

## Parameters that matter

Kazrog KClip 3 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Input gain, ceiling and unity link.**
- **Mode** — smooth, crisp, tube, tape, germanium, guitar amp and broken-speaker types.
- **Softness.**
- **Band crossovers and gain** in multiband.
- **Oversampling.**

## Recipes

- **Loud master:** crisp or smooth, 1.5–3 dB, softness low, then a limiter with 1–2 dB.
- **Metal guitars bus:** tape mode, 2 dB, highs calmer.
- **Trap drums:** crisp, 3–4 dB.
- **Master with a heavy low end:** multiband, clip the lows less than the mids.

## Common mistakes

- **Multiband clipping as a first choice:** crossovers change the balance. Try single band
  first.
- **Judging at a higher level:** link input and output.
- **Chasing loudness of a finished, limited master:** clip the drums in the mix instead.

## What to check

- `describe_device` → `identity.plugin` shows KClip 3; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
