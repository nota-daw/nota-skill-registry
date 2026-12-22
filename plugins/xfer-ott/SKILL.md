---
name: xfer-ott
description: How to use Xfer OTT in Nota - heavy three-band upward and downward compression, with recipes for supersaws, growls, drums, plucks and parallel use at safe depths.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [multiband, compressor, edm, free, plugin]
targets:
  plugin: { format: VST3, name: "OTT", vendorUrl: "https://xferrecords.com/freeware" }
---

# Xfer OTT

## What it is for

A free three-band compressor that both lowers loud parts and raises quiet ones, with fixed
aggressive settings. It is the known sound of EDM, dubstep and future bass leads: bright, dense
and in your face.

Choose it to match a preset or tutorial that uses it. Nota Prism is the built-in three-band
compressor of this type, and `vitottx` is an open-source one in Nota's plug-in store.

**Install:** free of charge, but only from Xfer Records (xferrecords.com); its licence does not
allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input gain → split in low, mid and high → upward and downward compression per band → band gains
→ depth (mix) → output gain.

## Parameters that matter

Xfer OTT has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Depth** — wet amount; the most important control.
- **Time** — scales attack and release.
- **Low, mid and high gain.**
- **Upward and downward strength.**
- **Input and output gain.**

## Recipes

- **Supersaw:** depth 25–35 %, high gain −2 dB, high-pass at 150 Hz after it with `nota-eq-8`.
- **Growl bass:** depth 50–70 % on the mid layer only; the sub stays out.
- **Plucks:** depth 20 % so tails and delays come forward.
- **Drum loop:** depth 15 %, time 50 %, low gain slightly up.

## Common mistakes

- **Depth at 100 %, the value it loads with:** harsh, noisy and flat.
- **Placing it after reverb:** the tail becomes as loud as the note. Put it before, or do it on
  purpose.
- **On a sub bass:** the level starts to wobble. Split it off.
- **Two in a row across synth and bus:** noise and hiss rise.

## What to check

- `describe_device` → `identity.plugin` shows OTT; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
