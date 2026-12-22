---
name: izotope-rx-11
description: How to use iZotope RX 11 in Nota - which module fixes which problem, live or in the editor, with recipes for vocal clean-up, hum, clicks, room and sample repair.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [restoration, noise, vocal, editing, plugin]
targets:
  plugin: { format: VST3, name: "RX 11 Voice De-noise", vendorUrl: "https://www.izotope.com/en/products/rx.html" }
---

# iZotope RX 11

## What it is for

An audio repair suite: a stand-alone spectral editor and a set of separate plug-ins such as
Voice De-noise, De-click, De-clip, De-hum, De-plosive, De-ess, De-reverb, Mouth De-click and
Repair Assistant.

Choose it for recordings that cannot be repeated. For simple background noise `nota-shutter` is
enough, `nota-dynamic-eq` handles sibilants, and DeepFilter Noise Reduction
(`deepfilternet3-vst3`) in Nota's plug-in store cleans speech for free.

**Install:** commercial, from iZotope (izotope.com) only. It is not in Nota's plug-in store.

## Signal flow

Repair order in the chain: de-clip → de-click and mouth de-click → de-hum → de-plosive →
de-noise → de-reverb → then EQ and compression.

## Parameters that matter

iZotope RX 11 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Voice De-noise: threshold, reduction and adaptive mode.**
- **De-click: sensitivity and click type.**
- **De-hum: base frequency (50 or 60 Hz) and number of harmonics.**
- **De-clip: threshold; De-reverb: reduction.**
- **Output of the removed part only** — available in most modules.

## Recipes

- **Home vocal:** mouth de-click 3–4, voice de-noise 6 dB, de-plosive, then the vocal chain.
- **Guitar hum:** 50 or 60 Hz with 4–6 harmonics.
- **Clipped take:** de-clip with the threshold just under the flat peaks, output −3 dB.
- **Vinyl sample:** light de-click, keep the noise.

## Common mistakes

- **12 dB of noise reduction or more:** watery artefacts. Do two light passes.
- **De-noise after compression:** the noise level moves and is harder to catch.
- **Many live modules with high latency:** render the cleaned file and turn them off.
- **Spectral repair wanted in the plug-in chain:** that is the stand-alone editor's work, by
  the user.

## What to check

- `describe_device` → `identity.plugin` shows RX 11 Voice De-noise; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The name in the plug-in list: each module is a separate plug-in, and this skill's target
  matches Voice De-noise only.
