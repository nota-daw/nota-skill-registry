---
name: waves-puigtec-eqp-1a
description: How to use a Pultec-style EQP-1A (Waves PuigTec; also UAD and Kiive) in Nota - boost and attenuate together, with recipes for kick, bass, vocals and mix bus.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, analog, bass, kick, plugin]
targets:
  plugin: { format: VST3, name: "PuigTec EQP1A Stereo", vendorUrl: "https://www.waves.com/plugins/puigtec-eqs" }
---

# Pultec EQP-1A (Waves PuigTec)

## What it is for

A model of the passive tube program equalizer known for smooth, wide boosts. Its trick is that
low boost and low attenuation act at slightly different places, so using both gives weight with
a dip just above it. Universal Audio and Kiive Audio make their own versions with the same
controls.

Choose it for low-end weight and soft top on single sounds and buses. `nota-eq-8` can draw the
same curve: a low shelf boost with a bell cut above it. Nota's plug-in store also has the
open-source `pult-eq`.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → passive low section (boost and attenuate at one selected frequency) → high boost bell
with bandwidth → high attenuation shelf → tube gain stage → output.

## Parameters that matter

Pultec EQP-1A (Waves PuigTec) has no adapter profile in Nota yet. Find each control below by
name in the list `describe_device` returns and address it by its stable id; exact names can
differ between versions. What the plug-in does not expose is set in its own editor.

- **Low frequency** — 20, 30, 60 or 100 Hz, shared by boost and attenuation.
- **Low boost and low attenuation.**
- **High boost frequency, boost and bandwidth** — 3 to 16 kHz; broad bandwidth gives a lower
  peak.
- **High attenuation and its frequency** — 5, 10 or 20 kHz.

## Recipes

- **Kick:** 60 Hz, boost 5, attenuation 4, high boost 2 at 5 kHz for the beater.
- **Bass:** 100 Hz, boost 3, attenuation 2, high boost off.
- **Vocal:** high boost 3 at 12 kHz with broad bandwidth, high attenuation 1 at 20 kHz.
- **Mix bus:** 30 Hz boost 1.5, 16 kHz boost 1.5, level matched.

## Common mistakes

- **Reading the knobs as decibels:** the scale is 0–10, not dB.
- **Boosting 30 Hz because the meter allows it:** check on small speakers and with `nota-lens`.
- **Hum and noise left on:** switch the modelled mains noise off.

## What to check

- `describe_device` → `identity.plugin` shows PuigTec EQP1A Stereo; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The name in the plug-in list: Waves lists separate mono and stereo versions, and other makers
  use their own names, so this skill's target matches only the Waves stereo one.
