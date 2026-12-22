---
name: decent-sampler
description: How to use Decent Sampler in Nota - loading free community libraries and shaping them, with recipes for felt pianos, textures, small ensembles and lo-fi parts.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [sampler, free, keys, texture, plugin]
targets:
  plugin: { format: VST3, name: "DecentSampler", vendorUrl: "https://www.decentsamples.com/product/decent-sampler-plugin/" }
---

# Decent Sampler

## What it is for

A free sample player by Dave Hilowitz that opens instruments in the DecentSampler format,
thousands of which are shared by the Pianobook community and by small developers. Each
instrument brings its own small panel.

Choose it to play one of those libraries. If you have the samples themselves, `nota-mosaic` can
hold them inside the project.

**Install:** free of charge, but only from Decent Samples (decentsamples.com); its licence does
not allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

One instrument per instance: sample zones and round-robins → amplitude envelope → effects the
library defines (filter, reverb, delay, chorus and others) → output.

## Parameters that matter

Decent Sampler has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **The library's own controls** — usually attack, release, tone and reverb; they differ
  between instruments.
- **Modulation wheel and expression** — where the library maps them to dynamics.
- **Output volume.**

## Recipes

- **Felt piano:** a felt or upright library, attack a touch up, velocity compressed with
  `nota-velocity`, `nota-reverb` with 2 s decay on a send.
- **Homemade ensemble:** two or three odd solo instruments on separate tracks, panned, in the
  same `nota-chamber`.
- **Texture:** a tonal field-recording library, long release, low-pass at 4 kHz, very quiet
  under the verse.
- **Lo-fi lead:** a toy or thumb piano, `nota-vintage` wow, `nota-delay` 1/8 dotted.

## Common mistakes

- **Assuming all libraries are free to use in any way:** each has its own licence. Read it.
- **Uneven tuning and noise:** these are charming alone and messy in layers; tune with the
  pitch control and high-pass.
- **Controls from one library used on another:** read the parameter list again after changing
  the instrument.

## What to check

- `describe_device` → `identity.plugin` shows DecentSampler; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The name of the loaded library in the plug-in's window: a moved library file loads as
  silence.
