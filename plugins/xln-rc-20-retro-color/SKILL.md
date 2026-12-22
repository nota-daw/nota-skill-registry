---
name: xln-rc-20-retro-color
description: How to use XLN RC-20 Retro Color in Nota - six wear modules and magnitude, with recipes for lo-fi keys, trap melodies, vocals, drums and breakdown filters.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [lo-fi, vinyl, tape, texture, plugin]
targets:
  plugin: { format: VST3, name: "RC-20 Retro Color", vendorUrl: "https://www.xlnaudio.com/products/addictive_fx/effect/rc-20_retro_color" }
---

# XLN RC-20 Retro Color

## What it is for

A lo-fi effect with six modules: noise, wobble, distort, digital, space and magnetic. It gives
keys, guitars and loops the sound of old media and is used constantly in lo-fi hip-hop, trap
and pop.

Choose it for its presets and single magnitude slider. `nota-vintage` has the era characters,
wow, flutter, noise and wear; `nota-crush` the digital part.

**Install:** commercial, from XLN Audio (xlnaudio.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → noise, wobble (pitch), distort, digital (bits and rate), space (reverb), magnetic
(dropouts and wear) → tone filters → width and output. The magnitude slider scales all modules.

## Parameters that matter

XLN RC-20 Retro Color has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Magnitude** — the overall amount; the best automation target.
- **Module amounts and on/off.**
- **Noise type, follow and ducking.**
- **Wobble rate and wow/flutter balance.**
- **Tone low and high cut, and output.**

## Recipes

- **Lo-fi keys:** wobble 25 %, vinyl noise low with follow, magnetic 20 %, high cut 6 kHz.
- **Trap melody:** distort 15 %, digital 10 %, space off, magnitude 60 %.
- **Verse vocal filter:** band-limited tone and light distort, magnitude to 0 in the chorus.
- **Drum loop:** digital on with a 12-bit feel, magnetic low, noise off.

## Common mistakes

- **Noise on every instance:** hiss builds up and continues in pauses. One source of noise per
  song.
- **Wobble on bass or several tuned parts:** the song goes out of tune.
- **Presets used at 100 %:** lower magnitude first.

## What to check

- `describe_device` → `identity.plugin` shows RC-20 Retro Color; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
