---
name: gullfoss
description: How to use Soundtheory Gullfoss in Nota - an automatic EQ that reveals and tames, with recipes for masters, buses, dull recordings and spoken voice, and safe amounts.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, automatic, mastering, mixing, plugin]
targets:
  plugin: { format: VST3, name: "Gullfoss", vendorUrl: "https://www.soundtheory.com/home" }
---

# Soundtheory Gullfoss

## What it is for

An automatic equalizer that changes many times per second, driven by a model of hearing. It
brings out masked parts and reduces dominant ones. It is used on buses and masters to add
clarity without choosing frequencies.

Choose it as a final polish on a good mix. For a problem you can name, use `nota-eq-8` or
`nota-dynamic-eq`, where the change is known and repeatable.

**Install:** commercial, from Soundtheory (soundtheory.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → analysis within the set frequency range → continuous EQ (Recover raises, Tame lowers) →
bias, brighten and boost offsets → output gain.

## Parameters that matter

Soundtheory Gullfoss has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Recover** — lifts what is masked.
- **Tame** — lowers what masks.
- **Bias** — moves the balance between the two; positive leans to recover.
- **Brighten and Boost** — tilt toward highs, and toward lows and highs against the middle.
- **Range limits** — the area it may touch.

## Recipes

- **Master:** Recover 10–20, Tame 10–25, range from 60 Hz to 16 kHz, matched level.
- **Dull demo mix:** Recover 30, Brighten slightly up, then compare to a reference.
- **Synth bus:** Tame 30 to open space for the vocal.
- **Podcast voice:** Recover 15, Tame 30, after `nota-compressor`.

## Common mistakes

- **Values over 50:** the tone starts to breathe with the music.
- **On every channel and on the master:** they correct each other. One or two places in a
  project.
- **Comparing louder with softer:** match output gain before deciding.

## What to check

- `describe_device` → `identity.plugin` shows Gullfoss; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
