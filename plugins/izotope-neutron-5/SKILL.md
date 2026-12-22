---
name: izotope-neutron-5
description: How to use iZotope Neutron 5 in Nota - the Mix Assistant as a starting point and its modules, with recipes for vocals, drums, bass and unmasking.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [channel-strip, assistant, mixing, plugin, multiband]
targets:
  plugin: { format: VST3, name: "Neutron 5", vendorUrl: "https://izotope.com/products/neutron" }
---

# iZotope Neutron 5

## What it is for

A modular mixing suite: EQ, compressors, gate, exciter, transient shaper, sculptor, unmask,
clipper, density and phase modules in one window, and a Mix Assistant that listens to a track
and proposes a chain for a target tone.

Choose it for a quick starting chain or for multiband transient shaping. For separate,
predictable steps use Nota's devices one by one; an agent can read and set those by name.

**Install:** commercial, from iZotope (izotope.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → modules in the order shown, each with its own bands and mix → output with limiter →
output. The Assistant fills the modules and shows a few summary controls.

## Parameters that matter

iZotope Neutron 5 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Module enable buttons** — see what is really active.
- **Assistant macro controls** — tone match, punch, distortion, width.
- **EQ band gains and dynamic thresholds; compressor thresholds per band.**
- **Exciter drive and blend; transient attack and sustain.**
- **Global input and output gain.**

## Recipes

- **Vocal:** run the Assistant on the loudest section, halve the EQ and exciter, disable what
  makes no difference.
- **Drum punch:** transient shaper with attack +3 in the middle band, sustain −2 in the low
  band, clipper 1–2 dB.
- **Unmask:** on the guitars, key from the vocal, 20–30 %.
- **Bass:** two-band compression split at 150 Hz, exciter only on the upper band.

## Common mistakes

- **Accepting the Assistant as final:** it hears one track, not your song.
- **Running it while playback is on a quiet part:** thresholds end up wrong.
- **The Assistant started by automation or an agent:** it works only in the plug-in's window,
  with the user.
- **Every module on:** latency and CPU for little gain.

## What to check

- `describe_device` → `identity.plugin` shows Neutron 5; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
