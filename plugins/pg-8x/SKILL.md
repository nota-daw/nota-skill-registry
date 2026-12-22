---
name: pg-8x
description: How to use ML-VST PG-8X in Nota - a free JX-8P-style poly that reads original SysEx patches, with recipes for strings, brass, glassy pads and synth-pop keys.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, free, plugin, pad]
targets:
  plugin: { format: VST2, name: "PG-8X", vendorUrl: "https://sites.google.com/site/mlvst0/" }
---

# ML-VST PG-8X

## What it is for

A free synthesizer modelled on the Roland JX-8P with its programmer: two digitally controlled
oscillators with sync and cross-modulation, a smooth 24 dB filter and a chorus. It is
patch-compatible with the hardware, so original SysEx sounds load.

Choose it for authentic mid-1980s strings, soft brass and glassy pads. `nota-twin` is the
built-in alternative for a similar pad.

**Install:** free of charge, but only from ML-VST (Martin Lüders) (sites.google.com); its
licence does not allow redistribution, so it is not in Nota's plug-in store. It is a VST2
plug-in: Nota finds it only when the VST2 folder it is in is on the scan list in Preferences.

## Signal flow

DCO 1 and DCO 2 (sync or cross-modulation between them) → mixer with its own envelope control →
non-resonant high-pass → low-pass filter → amplifier → chorus → output. Two envelopes are
shared by pitch, mix, filter and level.

## Parameters that matter

ML-VST PG-8X has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **DCO 2 tune and cross-modulation mode** — bells, sync and metallic tones.
- **Mixer envelope amount** — fades DCO 2 in or out over a note.
- **VCF cutoff, resonance and envelope amount; HPF step.**
- **Envelope 1 and 2 attack, decay, sustain, release.**
- **Chorus mode** — off, 1 or 2.

## Recipes

- **Warm strings:** two saws slightly detuned, cutoff half open, attack 400 ms, release 1 s,
  chorus 1.
- **Soft brass:** the same with a filter envelope of 40 ms attack and medium amount, velocity
  on.
- **Glass pad:** cross-modulation on with DCO 2 a fifth or an octave up, fading in with the
  mixer envelope, chorus 2.
- **Hollow keys:** square waves, high-pass step 1, short decay with a little sustain.

## Common mistakes

- **Looking for a VST3 file:** the published builds are VST2.
- **Chorus plus `nota-chorus`:** one is enough; doubling smears the pitch.
- **High-pass at zero under a bass line:** raise it one step for pads.

## What to check

- `describe_device` → `identity.plugin` shows PG-8X; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
