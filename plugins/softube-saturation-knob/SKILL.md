---
name: softube-saturation-knob
description: How to use the free Softube Saturation Knob in Nota - one knob and three modes, with recipes for bass, vocals, drums, synths and parallel use.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [saturation, free, simple, mixing, plugin]
targets:
  plugin: { format: VST3, name: "Saturation Knob", vendorUrl: "https://www.softube.com/products/plug-ins/saturation-knob" }
---

# Softube Saturation Knob

## What it is for

A free one-knob output distortion taken from Softube's channel models. Three modes decide which
part of the spectrum stays clean.

Choose it when speed matters more than options. `nota-forge` gives the same with drive, tone
and mix in units.

**Install:** free of charge, but only from Softube (softube.com); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → saturation with the selected spectrum focus → output. There is no mix or output
control.

## Parameters that matter

Softube Saturation Knob has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Saturation** — amount.
- **Mode** — keep high (highs stay clean), neutral, keep low (lows stay clean).

## Recipes

- **Bass guitar:** keep low, a third up.
- **Vocal:** keep high, 10–20 %.
- **Dull snare:** neutral, half.
- **Parallel synth dirt:** on a return track at 80 %, level −15 dB under the dry sound.

## Common mistakes

- **No output control:** it gets louder. Match with `nota-utility.Gain` after it.
- **Neutral on full mixes with heavy bass:** the bass triggers distortion of everything.
- **Looking for a mix knob:** use a send.

## What to check

- `describe_device` → `identity.plugin` shows Saturation Knob; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
