---
name: waves-cla-76
description: How to use Waves CLA-76 in Nota - 1176-style fast compression where input sets the amount, with recipes for vocals, snare, room mics, bass and parallel drums.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, fet, vocal, drums, plugin]
targets:
  plugin: { format: VST3, name: "CLA-76 Stereo", vendorUrl: "https://www.waves.com/plugins/cla-76-compressor-limiter" }
---

# Waves CLA-76

## What it is for

A model of the classic FET limiting amplifier in two revisions: Bluey, dirtier, and Blacky,
cleaner. It is fast and adds edge, for vocals, drums, bass and guitars that should sit in
front.

Choose it for that exact attitude. `nota-compressor` with its FET character and a fast attack
gives the same function.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Input gain into a fixed threshold → FET gain reduction with ratio buttons → output gain.
Harmonics rise with the drive.

## Parameters that matter

Waves CLA-76 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Input** — more input means more compression; there is no threshold control.
- **Output** — make-up gain.
- **Attack and release** — 1 to 7, and 7 is the fastest.
- **Ratio** — 4, 8, 12, 20 or all buttons.
- **Revision, analog noise and mix.**

## Recipes

- **Lead vocal:** Blacky, 4:1, attack 3, release 6, 4–7 dB of reduction, `nota-compressor` in
  opto character after it for 2 dB.
- **Snare:** 4:1, attack 2, release 7, 5 dB.
- **Room microphones:** all buttons, attack 7, release 7, mixed low.
- **Bass:** Bluey, 8:1, attack 3, release 5, 5 dB.

## Common mistakes

- **Reading attack as time:** 1 is slow and 7 is fast.
- **Analog noise on many tracks:** switch it off.
- **Forgetting to lower output when raising input:** the comparison is false.

## What to check

- `describe_device` → `identity.plugin` shows CLA-76 Stereo; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
