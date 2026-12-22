---
name: fabfilter-pro-q-4
description: How to use FabFilter Pro-Q 4 in Nota - dynamic and spectral bands, mid/side and phase modes, with recipes for vocals, bass, drum bus and mastering EQ.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, dynamic-eq, mixing, mastering, plugin]
targets:
  plugin: { format: VST3, name: "FabFilter Pro-Q 4", vendorUrl: "https://www.fabfilter.com/products/pro-q-4-equalizer-plug-in" }
---

# FabFilter Pro-Q 4

## What it is for

A precise, transparent equalizer with up to 24 bands. Any band can be static, dynamic or
spectral (acting only on the peaks inside its range), and any band can work on left, right, mid
or side. A character mode adds slight analog-style saturation.

Choose it for more than eight bands, spectral bands or matching to a reference. `nota-eq-8`
covers static, mid/side and linear-phase EQ and `nota-dynamic-eq` covers eight dynamic bands,
with named values an agent can set reliably.

**Install:** commercial, from FabFilter (fabfilter.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → bands in series (each with type, frequency, gain, Q, slope, stereo placement and
optional dynamics) → character → output gain. A side-chain input can drive dynamic bands.

## Parameters that matter

FabFilter Pro-Q 4 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Band enabled, frequency, gain, Q, shape and slope** — repeated for each band; set the
  enabled control too, or the band does nothing.
- **Band dynamic range and threshold** — negative range on a boost or cut means it reacts to
  level.
- **Band stereo placement** — stereo, left, right, mid or side.
- **Processing mode** — zero latency, natural phase or linear phase.
- **Output level and gain scale.**

## Recipes

- **Vocal:** high-pass 80–100 Hz, dynamic cut of 3 dB near 300 Hz, spectral band 2–5 kHz for
  harshness, shelf +2 dB at 12 kHz.
- **Bass and kick:** a dynamic cut at 60 Hz on the bass with the kick as external side-chain.
- **Drum bus:** cut 2 dB at 400 Hz, wide +1 dB at 8 kHz on the side channel.
- **Master:** moves of 1 dB or less, natural phase, low cut at 25 Hz, side channel high-passed
  at 100 Hz.

## Common mistakes

- **Linear phase on drums:** it adds latency and pre-ringing. Use natural phase or zero
  latency.
- **EQ by eye:** the analyzer shows where energy is, not where the problem is. Compare with
  bypass at equal loudness.
- **Ten narrow cuts on one track:** if it needs that many, change the source.

## What to check

- `describe_device` → `identity.plugin` shows FabFilter Pro-Q 4; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- `nota-lens` after it, and the output level with and without the plug-in within 0.5 dB.
