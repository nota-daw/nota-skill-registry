---
name: auto-tune-pro-11
description: How to use Antares Auto-Tune Pro 11 in Nota - key, retune speed and humanize, graph mode and harmonies, with recipes for natural, pop, hard-tuned and doubled vocals.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [pitch-correction, vocal, tuning, plugin, harmony]
targets:
  plugin: { format: VST3, name: "Auto-Tune Pro 11", vendorUrl: "https://www.antarestech.com/products/pitch-correction/pro" }
---

# Antares Auto-Tune Pro 11

## What it is for

The standard real-time pitch corrector. Auto mode moves notes to a scale at a chosen speed;
Graph mode edits single notes. Version 11 adds a harmony player and multi-view.

Choose it for its known hard-tune sound or for note editing. `nota-auto-shift` has key, scale,
speed, humanize, formant and MIDI control in Nota.

**Install:** commercial, from Antares (antarestech.com) only. It is not in Nota's plug-in
store.

## Signal flow

Vocal input → pitch detection for the chosen input type → correction to key and scale → formant
and throat, vibrato → harmonies → output.

## Parameters that matter

Antares Auto-Tune Pro 11 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Key and scale** — must be right before anything else.
- **Retune speed** — 0 is instant, 20–50 natural.
- **Flex-Tune** — leaves expressive notes alone. **Humanize** — relaxes long notes.
- **Input type and tracking.**
- **Formant, transpose and mix.**

## Recipes

- **Natural pop:** retune 20–30, flex 20, humanize 25.
- **Trap hard tune:** retune 0, flex 0, humanize 0, the exact scale.
- **Rescue one phrase:** keep auto mode gentle and draw the note in graph mode.
- **Harmony:** a third and a fifth, panned, 10 dB under the lead, formant −/+ small.

## Common mistakes

- **Wrong key:** clean notes are moved to wrong ones. Find the key first.
- **After reverb, delay or distortion:** detection fails. Place it first in the chain.
- **Doubles all tuned at speed 0:** they phase with the lead. Use slower values.
- **Graph edits asked from an agent:** they are made only in the window, by the user.

## What to check

- `describe_device` → `identity.plugin` shows Auto-Tune Pro 11; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
