---
name: izotope-vinyl
description: How to use the free iZotope Vinyl in Nota - record noise, wear, year and spin-down, with recipes for lo-fi beats, intros, sampled feel and stop effects.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [lo-fi, vinyl, noise, free, plugin]
targets:
  plugin: { format: VST3, name: "Vinyl", vendorUrl: "https://izotope.com/products/vinyl" }
---

# iZotope Vinyl

## What it is for

A free simulation of a record player: dust, scratches, warp, wear, motor noise, the frequency
range of different decades and a spin-down button. It is a quick way to an old-record feel.

Choose it for the spin-down and decade settings. `nota-vintage` in its vinyl mode has crackle,
wear and wow with automation-ready names.

**Install:** free of charge, but only from iZotope (izotope.com); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → bandwidth of the chosen year → wear → warp (pitch) → added noises (mechanical,
electrical, dust, scratch) → optional lo-fi compression → output.

## Parameters that matter

iZotope Vinyl has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Year** — from 1930 to 2000.
- **Dust, scratch, mechanical and electrical noise levels.**
- **Warp depth and model; wear.**
- **RPM** — 33, 45 or 78.
- **Spin down.**

## Recipes

- **Lo-fi beat:** 1970, dust low, warp 10 %, on the melody bus only.
- **Old-radio intro:** 1930, wear 40 %, switched off at the drop.
- **Track stop:** spin down on the last beat of a break.
- **Sampled feel:** your own chord loop through 1960, resampled and chopped in `nota-sampler`.

## Common mistakes

- **Noise during silence:** automate bypass or the levels at the end of the song.
- **On the master from start to end:** it dulls the drums as well.
- **Loud scratches on the beat:** they sound like mistakes.

## What to check

- `describe_device` → `identity.plugin` shows Vinyl; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
