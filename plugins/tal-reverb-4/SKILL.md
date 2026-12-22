---
name: tal-reverb-4
description: How to use the free TAL-Reverb-4 in Nota - a modulated vintage plate with few controls, with recipes for synths, vocals, snares, ambient sends and dub.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [reverb, plate, vintage, free, plugin]
targets:
  plugin: { format: VST3, name: "TAL-Reverb-4", vendorUrl: "https://tal-software.com/products/tal-reverb-4" }
---

# TAL-Reverb-4

## What it is for

A free plate reverb with a diffuse, modulated 1980s character. It blooms quickly, needs almost
no settings and flatters synths, drum machines and vocals.

Choose it for that soft bloom at no cost. `nota-reverb` in plate mode with vintage on and some
modulation is close.

**Install:** free of charge, but only from TAL Software (tal-software.com); its licence does
not allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → pre-delay → diffuse, modulated plate algorithm → low and high cut → stereo width → dry
and wet.

## Parameters that matter

TAL-Reverb-4 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Size and decay.**
- **Pre-delay.**
- **Low cut and high cut.**
- **Diffusion and modulation.**
- **Dry, wet and stereo.**

## Recipes

- **Synth chord:** size 50 %, wet 25 %, low cut 200 Hz.
- **Vocal send:** size 40 %, pre-delay 30 ms, dry off.
- **Drum-machine snare:** size 25 %, wet 20 %, then `nota-shutter` closing the tail.
- **Ambient:** size 90 %, modulation up, after `nota-delay`.

## Common mistakes

- **Expecting a natural room:** it is a plate-like effect.
- **On the whole drum bus:** the kick washes out. Use a send without the kick.
- **Dry off on an insert by mistake:** the direct sound disappears.

## What to check

- `describe_device` → `identity.plugin` shows TAL-Reverb-4; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
