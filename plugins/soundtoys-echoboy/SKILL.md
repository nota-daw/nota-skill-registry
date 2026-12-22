---
name: soundtoys-echoboy
description: How to use Soundtoys EchoBoy in Nota - echo styles, modes and groove, with recipes for vocal slap, dub, rhythm patterns, widening and ducked throws.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [delay, tape, vocal, rhythm, plugin]
targets:
  plugin: { format: VST3, name: "EchoBoy", vendorUrl: "https://www.soundtoys.com/product/echoboy/" }
---

# Soundtoys EchoBoy

## What it is for

An echo with about thirty styles modelled on tape units, analog pedals and studio delays, four
modes (single, dual, ping-pong, rhythm) and saturation. It gives repeats a character that sits
behind a voice.

Choose it for a particular echo unit's tone. `nota-delay` has sync, ping-pong, tape mode,
diffusion and filters; add `nota-vintage` after it on a send for wear.

**Install:** commercial, from Soundtoys (soundtoys.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input drive and saturation → echo line in the chosen style and mode → low and high cut, style
EQ and wobble in the feedback → feedback → mix → output.

## Parameters that matter

Soundtoys EchoBoy has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Echo time** (ms, note or dotted/triplet) and **mode**.
- **Feedback.**
- **Low cut and high cut.**
- **Saturation, groove and feel** — shift repeats toward swing or ahead and behind.
- **Style, mix and output.**

## Recipes

- **Vocal slap:** tape style, 90–130 ms, no feedback, mix 15 %.
- **Dub:** dark tape style, 1/4 dotted, feedback 60 % moved by hand.
- **Synth rhythm:** rhythm mode, three or four taps on 1/16.
- **Wide guitar:** dual mode, 15 and 25 ms, no feedback, low mix.

## Common mistakes

- **Bright repeats competing with the words:** high cut at 3–5 kHz.
- **Feedback over 100 % unattended:** put `nota-ceiling` on the return.
- **Short double delays in mono:** check comb filtering with `nota-utility.Width` at 0.

## What to check

- `describe_device` → `identity.plugin` shows EchoBoy; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
