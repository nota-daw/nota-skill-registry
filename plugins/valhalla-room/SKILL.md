---
name: valhalla-room
description: How to use Valhalla Room in Nota - separate early and late reverb with damping, with recipes for drum rooms, vocals, orchestral halls, ambience and depth layers.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [reverb, room, mixing, natural, plugin]
targets:
  plugin: { format: VST3, name: "ValhallaRoom", vendorUrl: "https://valhalladsp.com/shop/reverb/valhalla-room/" }
---

# Valhalla Room

## What it is for

A clean, modern room and hall reverb with twelve algorithms and separate early and late
sections. It places sounds in a believable space and has modulated modes for bigger tails.

Choose it for natural depth in a mix. `nota-reverb` with its early reflections and
`nota-chamber` with impulse responses cover this.

**Install:** commercial, from Valhalla DSP (valhalladsp.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → pre-delay → early section (size, cross, modulation) → sends to late → late section
(size, cross, modulation, two-band decay multipliers) → depth (early/late balance) → high cut →
mix.

## Parameters that matter

Valhalla Room has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Decay and pre-delay.**
- **Depth** — low is close, high is far.
- **Early size, and early send into late.**
- **Bass multiplier and crossover; high multiplier and crossover.**
- **High cut and mix.**

## Recipes

- **Drum room:** a room mode, decay 0.6 s, depth 30 %, mix 15 %.
- **Vocal ambience:** decay 0.9 s, pre-delay 20 ms, high cut 7 kHz.
- **Orchestral hall:** decay 2.4 s, depth 70 %, bass multiplier 1.1.
- **Depth layers:** two sends, one short with low depth for near sounds and one long with high
  depth for far ones.

## Common mistakes

- **Depth at 100 % on a lead:** it moves to the back row.
- **Bass multiplier high in a dense mix:** boom.
- **Pre-delay in milliseconds unrelated to the song:** 1/64 or 1/32 of the tempo fits better.

## What to check

- `describe_device` → `identity.plugin` shows ValhallaRoom; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
