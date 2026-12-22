---
name: soundtoys-decapitator
description: How to use Soundtoys Decapitator in Nota - five analog styles with punish and tone, with recipes for bass, vocals, drums, synths and parallel dirt.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [saturation, distortion, analog, mixing, plugin]
targets:
  plugin: { format: VST3, name: "Decapitator", vendorUrl: "https://www.soundtoys.com/product/decapitator/" }
---

# Soundtoys Decapitator

## What it is for

An analog saturation model with five styles: A (tape-style preamp), E (console), N (transformer
preamp), T (tube triode) and P (tube pentode). It ranges from slight warmth to destruction and
reacts to playing dynamics.

Choose it when one knob should give a convincing analog edge. `nota-forge` offers three
routable stages, and `nota-valve` amp tones.

**Install:** commercial, from Soundtoys (soundtoys.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → low cut → drive stage in the selected style → tone tilt → high cut (with a steep
option) → mix → output with optional auto gain.

## Parameters that matter

Soundtoys Decapitator has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Drive** and **Punish** — punish adds a large extra boost.
- **Style** — A, E, N, T, P.
- **Low cut with thump** — thump adds a bump at the cut frequency.
- **Tone, high cut and steep.**
- **Mix, output and auto gain.**

## Recipes

- **Bass audible on phones:** style N or T, drive 4, mix 40 %, high cut 5 kHz.
- **Vocal edge:** style E, drive 2–3, mix 30 %.
- **Snare:** style A, drive 5, mix 50 %.
- **Destroyed drum return:** punish on, style P, low cut 150 Hz, return at −15 dB.

## Common mistakes

- **Auto gain off while turning drive:** loudness hides the damage.
- **Drive on sub frequencies:** use the low cut or a split.
- **The same style on every track:** harmonics pile up in the low mids.

## What to check

- `describe_device` → `identity.plugin` shows Decapitator; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
