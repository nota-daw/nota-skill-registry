---
name: graillon-3
description: How to use Auburn Sounds Graillon 3 in Nota - free live pitch correction and shifting, with recipes for hard tune, octave doubles, robotic voices and light tuning.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [pitch-correction, vocal, voice-changer, free, plugin]
targets:
  plugin: { format: VST3, name: "Graillon 3", vendorUrl: "https://www.auburnsounds.com/products/Graillon.html" }
---

# Auburn Sounds Graillon 3

## What it is for

A live voice changer with pitch correction, pitch shift and formant control plus small channel
effects. The free edition corrects and shifts pitch; the full edition adds pitch-tracking
modulation, a doubler and microtuning.

Choose it for its voice effects. `nota-auto-shift` corrects by key or MIDI and shifts formants
in Nota.

**Install:** free edition and a paid full edition, from Auburn Sounds (auburnsounds.com). It is
not in Nota's plug-in store.

## Signal flow

Input → pitch-tracking modulation (full edition) → pitch correction to the allowed notes →
pitch shift with formant control → effects such as preamp, chorus, compressor → dry and wet
mix.

## Parameters that matter

Auburn Sounds Graillon 3 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Correction amount and speed (smoothing).**
- **Allowed notes** — switch off those outside the scale.
- **Pitch shift in semitones and formant.**
- **Dry and wet levels.**
- **Low latency choice** where offered.

## Recipes

- **Hard tune:** correction full, fastest speed, only scale notes on.
- **Octave-down double:** shift −12, dry on, wet −10 dB.
- **Light tuning:** medium speed, all scale notes on, wet only.
- **Monster or cartoon voice:** shift and formant moved together by 4–7 semitones.

## Common mistakes

- **All twelve notes allowed:** out-of-key notes are only polished.
- **Dry and wet together for tuning:** chorus-like doubling. Turn dry off.
- **Polyphonic input:** it is for one voice.

## What to check

- `describe_device` → `identity.plugin` shows Graillon 3; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
