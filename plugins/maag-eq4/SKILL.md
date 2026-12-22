---
name: maag-eq4
description: How to use Maag EQ4 in Nota - six fixed musical bands and the Air Band, with recipes for airy vocals, warm keys, guitars and gentle bus sweetening.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, air, vocal, analog, plugin]
targets:
  plugin: { format: VST3, name: "Maag EQ4", vendorUrl: "https://www.plugin-alliance.com/products/eq4" }
---

# Maag EQ4

## What it is for

A model of a simple hardware equalizer with fixed bands: Sub at 10 Hz, 40, 160 and 650 Hz, a
shelf at 2.5 kHz and the Air Band, a very wide boost with a selectable corner from 2.5 to 40
kHz. It adds openness to vocals without harshness.

Choose it for quick sweetening by ear. A wide high shelf in `nota-eq-8` gives a very similar
lift; the free Luftikus follows the same idea.

**Install:** commercial, from Plugin Alliance (plugin-alliance.com) only. It is not in Nota's
plug-in store.

## Signal flow

Input level → fixed bands in parallel → shelf → Air Band → output. Boosts interact broadly
because the bands are wide.

## Parameters that matter

Maag EQ4 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Air gain and Air frequency** — the frequency at 40 kHz lifts only the edge of the treble;
  at 5 or 10 kHz it is clearly heard.
- **2.5 kHz shelf** — presence; often lowered while Air is raised.
- **160 Hz and 650 Hz** — warmth and boxiness.
- **40 Hz and Sub** — weight.
- **Level trim.**

## Recipes

- **Airy vocal:** Air 20 kHz, +3 to +5 steps, 650 Hz down 1 dB, `nota-dynamic-eq` as a de-esser
  after it.
- **Dark electric piano:** Air 10 kHz +2, 160 Hz −1.
- **Acoustic guitar:** Air 40 kHz +4, 160 Hz −2.
- **Mix bus:** Air 40 kHz +1.5, Sub +1, trim to match level.

## Common mistakes

- **Air on every track:** hiss, breaths and cymbals add up. Use it on one or two lead parts.
- **No de-esser after a big Air boost:** sibilants rise with it.
- **Expecting surgical cuts:** the bands are far too wide.

## What to check

- `describe_device` → `identity.plugin` shows Maag EQ4; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
