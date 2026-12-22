---
name: valhalla-vintageverb
description: How to use Valhalla VintageVerb in Nota - many algorithms and three colour eras, with recipes for vocals, 80s snare, synth pads, dark halls and tidy sends.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [reverb, vintage, vocal, plugin, 80s]
targets:
  plugin: { format: VST3, name: "ValhallaVintageVerb", vendorUrl: "https://valhalladsp.com/shop/reverb/valhalla-vintage-verb/" }
---

# Valhalla VintageVerb

## What it is for

An algorithmic reverb inspired by hardware digital reverbs of the 1970s and 1980s, with many
modes (halls, plates, rooms, chambers, nonlinear, chaotic) and three colours that set the
bandwidth and modulation of each period.

Choose it for lush, modulated tails. `nota-reverb` has hall, room, plate and chamber with a
vintage switch, and `nota-chamber` does convolution and shimmer.

**Install:** commercial, from Valhalla DSP (valhalladsp.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → pre-delay → early diffusion and algorithm of the mode, modulated → damping and EQ → mix
→ output.

## Parameters that matter

Valhalla VintageVerb has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Mode and color** — 1970s dark and noisy, 1980s brighter, now full range.
- **Decay, pre-delay and size.**
- **High cut, low cut, and bass multiplier with its crossover.**
- **Attack and diffusion.**
- **Modulation rate and depth; mix (100 % on a send).**

## Recipes

- **Vocal plate:** plate mode, decay 1.8 s, pre-delay 40 ms, low cut 250 Hz, high cut 8 kHz.
- **80s snare:** nonlinear mode, decay short, pre-delay 0–10 ms, mix 25 %.
- **Synth pad:** concert hall, 1980s, decay 5 s, modulation up.
- **Dark ambience:** 1970s, decay 8 s, high cut 3 kHz.

## Common mistakes

- **Mix below 100 % on a send:** dry signal is doubled. Lock it to 100 %.
- **Full-range reverb:** the bass becomes muddy. Use the low cut.
- **Different long tails on every track:** two or three shared sends are enough.

## What to check

- `describe_device` → `identity.plugin` shows ValhallaVintageVerb; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
