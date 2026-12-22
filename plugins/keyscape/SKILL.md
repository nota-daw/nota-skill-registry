---
name: keyscape
description: How to use Spectrasonics Keyscape in Nota - deeply sampled keyboards with per-instrument controls, with recipes for soul keys, pop piano, clav funk and toy textures.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [piano, electric-piano, keys, plugin, sampled]
targets:
  plugin: { format: VST3, name: "Keyscape", vendorUrl: "https://www.spectrasonics.net/products/keyscape/" }
---

# Spectrasonics Keyscape

## What it is for

A collection of carefully sampled keyboards: a concert grand, wing upright, many electric
pianos, clavinets, toy pianos and rare hybrids, each with fitting amps and effects. Its sounds
can also be opened inside Omnisphere.

Choose it for recorded realism of a certain instrument. `nota-keys` covers tine, suitcase, reed
and clav pianos with modelled controls and no library.

**Install:** commercial, from Spectrasonics (spectrasonics.net) only. It is not in Nota's
plug-in store.

## Signal flow

Sampled instrument (some are duos of two) → character controls → amplifier, tremolo and effects
made for the patch → output.

## Parameters that matter

Spectrasonics Keyscape has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **The patch's front controls** — they change with the instrument: tone, colour, noise,
  release, tremolo.
- **Velocity curve** — set it for your playing or for programmed notes.
- **Effects on or off**, and the reverb amount.
- **Pedal and mechanical noise level.**

## Recipes

- **Neo-soul electric piano:** a suitcase-type patch, tremolo stereo and slow, ninth chords at
  velocity 50–85, `nota-compressor` lightly.
- **Pop grand:** the concert grand, release noise low, high-pass at 90 Hz, small plate from
  `nota-reverb`.
- **Funk clav:** a clav patch with its wah, short 1/16 notes, muted hits at velocity 40–60.
- **Fragile intro:** a toy or tack piano doubled an octave lower by a soft upright.

## Common mistakes

- **Long load times mistaken for a fault:** the grand is large; use the light versions for
  writing.
- **Everything in the same octave as the vocal:** move chords up or thin them out.
- **Amp drive in the patch plus `nota-forge`:** choose one source of dirt.

## What to check

- `describe_device` → `identity.plugin` shows Keyscape; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
