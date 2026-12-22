---
name: audio-damage-rough-rider-3
description: How to use the free Audio Damage RoughRider 3 in Nota - extreme pumping compression, with recipes for drum loops, room mics, parallel smash and side-chained pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, pumping, drums, free, plugin]
targets:
  plugin: { format: VST3, name: "RoughRider3", vendorUrl: "https://www.audiodamage.com/pages/free-and-legacy" }
---

# Audio Damage RoughRider 3

## What it is for

A free compressor with bite: ratios far beyond normal, a slightly dirty tone and strong
pumping. It is an effect for drums, loops and synths, not a corrective tool.

Choose it to destroy a drum loop pleasantly. `nota-compressor` with the punch or FET character
plus `nota-forge` can do it with more control.

**Install:** free of charge, but only from Audio Damage (audiodamage.com); its licence does not
allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → optional side-chain (external, with filter) → compressor → make-up → optional
full-bandwidth switch (off darkens the tone) → mix → output.

## Parameters that matter

Audio Damage RoughRider 3 has no adapter profile in Nota yet. Find each control below by name
in the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Sensitivity** — works as a threshold.
- **Ratio** — up to extreme limiting.
- **Attack and release** — release sets the pump rhythm.
- **Make-up and mix.**
- **Full bandwidth and external side-chain.**

## Recipes

- **Pumping break:** high ratio, attack 10 ms, release timed so that the level returns just
  before the next kick, mix 60 %.
- **Room mics:** everything high, blended low.
- **Parallel drums:** mix 25–30 %, attack slow enough to keep the hit.
- **Pumping pad:** external key from the kick, release to 1/8.

## Common mistakes

- **Using it on vocals for control:** choose a cleaner compressor.
- **Make-up up before the threshold:** sudden loud output. Set mix low first.
- **Release unrelated to tempo:** the groove limps.

## What to check

- `describe_device` → `identity.plugin` shows RoughRider3; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
