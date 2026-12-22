---
name: liquidsonics-seventh-heaven
description: How to use LiquidSonics Seventh Heaven in Nota - M7-style spaces with modulated tails, with recipes for vocals, strings, drums, piano and low reflections.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [reverb, hall, vocal, cinematic, plugin]
targets:
  plugin: { format: VST3, name: "Seventh Heaven", vendorUrl: "https://www.liquidsonics.com/software/seventh-heaven/" }
---

# LiquidSonics Seventh Heaven

## What it is for

A reverb that recreates a high-end hardware hall unit with a modulated convolution technique,
so it moves the way static impulse responses do not. It is polished and three-dimensional, a
favourite for vocals, film and ballads.

Choose it for a glossy lead vocal or an orchestra. `nota-chamber` blends an impulse response
with an algorithmic tail for a similar idea.

**Install:** commercial, from LiquidSonics (liquidsonics.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → pre-delay → early reflections → late reverb with modulation, and a separate very low
frequency section → master EQ → wet and dry.

## Parameters that matter

LiquidSonics Seventh Heaven has no adapter profile in Nota yet. Find each control below by name
in the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Preset or space** — most of the character.
- **Decay time and pre-delay (can sync).**
- **Early and late balance.**
- **Very low frequency level.**
- **Low and high roll-off; ducker; mix.**

## Recipes

- **Ballad vocal:** a plate or medium hall, 2.2 s, pre-delay 1/32, ducker 3–4 dB.
- **Strings:** large hall, 2.6 s, late up.
- **Snare:** short room or ambience, 0.7 s, low roll-off 200 Hz.
- **Piano:** chamber, 1.6 s, early up.

## Common mistakes

- **Low-frequency section up in pop:** it is meant for film and sparse music.
- **Many instances:** heavier than plain algorithmic reverbs. Share it over a send.
- **Editing the decay very far from the preset's own:** choose another preset.

## What to check

- `describe_device` → `identity.plugin` shows Seventh Heaven; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
