---
name: waves-j37-tape
description: How to use Waves Abbey Road J37 in Nota - tape formula, speed, bias and delay, with recipes for vocals, drums, mix bus, slapback and wobble.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [tape, saturation, analog, delay, plugin]
targets:
  plugin: { format: VST3, name: "J37 Stereo", vendorUrl: "https://www.waves.com/plugins/j37-tape" }
---

# Waves Abbey Road J37

## What it is for

A model of the four-track tube tape machine used at Abbey Road in the 1960s, with three oxide
formulas, two speeds, bias, wow and flutter and a tape delay.

Choose it for that machine's colour. `nota-vintage` in reel mode with drive and wow, plus
`nota-delay` in tape mode, is the built-in pair.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Input level → tape formula, bias and speed → wow and flutter, noise → tape delay (slap,
feedback or sync) → output.

## Parameters that matter

Waves Abbey Road J37 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Input and output level** (linkable) — input decides the saturation.
- **Tape speed** — 15 ips clearer, 7.5 ips warmer and darker.
- **Formula and bias.**
- **Wow, flutter and noise.**
- **Delay type, time, feedback and level.**

## Recipes

- **Vocal:** 15 ips, middle formula, input for light saturation, noise off.
- **Drum bus:** 7.5 ips, input hot, peaks rounded by 2–3 dB.
- **Mix bus:** 15 ips, newest formula, nominal bias, input moderate.
- **Slapback:** 110–140 ms, no feedback, level −12 dB, on rockabilly or indie vocals.

## Common mistakes

- **Noise enabled by default on several tracks:** turn it off.
- **7.5 ips on a finished bright mix:** it loses the top.
- **Wow on a piano beyond a trace:** seasick pitch.

## What to check

- `describe_device` → `identity.plugin` shows J37 Stereo; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
