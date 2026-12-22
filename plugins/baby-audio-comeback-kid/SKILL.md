---
name: baby-audio-comeback-kid
description: How to use Baby Audio Comeback Kid in Nota - an analog-flavoured delay with built-in ducking and flavours, with recipes for vocals, guitars, synths and throws.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [delay, analog, ducking, vocal, plugin]
targets:
  plugin: { format: VST3, name: "Comeback Kid", vendorUrl: "https://babyaud.io/comeback-kid-delay-plugin" }
---

# Baby Audio Comeback Kid

## What it is for

A simple analog-style delay with extra flavour controls (tape, cheap, swirl, sauce), attack and
sustain shaping of the repeats and a ducker. It is aimed at quick vocal, guitar and synth
echoes that stay out of the way.

Choose it for speed. `nota-delay` on a send with `nota-shutter` keyed from the dry track gives
the same ducked repeats.

**Install:** commercial, from Baby Audio (babyaud.io) only. It is not in Nota's plug-in store.

## Signal flow

Input → delay time and feedback → transient shaping of the repeats → filters → flavours →
stereo width or ping-pong → ducking from the dry sound → wet level.

## Parameters that matter

Baby Audio Comeback Kid has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Time, sync and feedback.**
- **Low cut and high cut.**
- **Ducker amount.**
- **Flavour buttons** — tape, cheap, swirl, sauce.
- **Attack and sustain of the repeats; ping-pong; output.**

## Recipes

- **Lead vocal:** 1/4, feedback 25 %, ducker up, high cut 5 kHz.
- **Guitar slap:** 110 ms, one repeat, tape.
- **Synth pluck:** 1/8 dotted, ping-pong, attack lowered so the repeats are soft.
- **Throw:** automate the send for the last word, feedback 60 %, swirl.

## Common mistakes

- **All flavours at once:** the repeats become a smear.
- **Ducker on a constant pad:** the echo is never heard.
- **Ping-pong on a centred lead with high level:** it pulls attention to the sides.

## What to check

- `describe_device` → `identity.plugin` shows Comeback Kid; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
