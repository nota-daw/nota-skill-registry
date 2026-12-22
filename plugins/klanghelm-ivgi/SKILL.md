---
name: klanghelm-ivgi
description: How to use the free Klanghelm IVGI in Nota - soft, level-dependent saturation, with recipes for vocals, drums, bass, buses and masters and good input level.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [saturation, free, mixing, warmth, plugin]
targets:
  plugin: { format: VST3, name: "IVGI2", vendorUrl: "https://klanghelm.com/contents/products/IVGI" }
---

# Klanghelm IVGI

## What it is for

A free saturation plug-in for smooth, dense colour, from barely audible on a master to clear
drive on drums. Its asymmetry control changes the harmonic character.

Choose it for gentle warmth at no cost. `nota-forge` with one stage at low drive is the
built-in equal.

**Install:** free of charge, but only from Klanghelm (klanghelm.com); its licence does not
allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input trim → saturation stage that depends on level and frequency (response) → asymmetric mix
of harmonics → output trim. Channels have small crosstalk like a console.

## Parameters that matter

Klanghelm IVGI has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Drive.**
- **Asym mix** — more even harmonics.
- **Response** — makes the drive react more to low or to high frequencies.
- **Input and output trim.**

## Recipes

- **Vocal:** drive 2–3, asym up.
- **Drum bus:** drive 5, response so that the kick drives less.
- **Bass:** drive 4, asym middle.
- **Mix bus:** drive under 1.

## Common mistakes

- **Feeding it at the wrong level:** it expects about −18 dBFS average. Trim the input.
- **Listening for distortion:** at useful settings the change is small; compare over a whole
  section.
- **Using it on ten tracks and the bus:** subtle amounts add up.

## What to check

- `describe_device` → `identity.plugin` shows IVGI2; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
