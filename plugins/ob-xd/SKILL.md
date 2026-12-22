---
name: ob-xd
description: How to use discoDSP OB-Xd in Nota - an Oberheim-style poly with voice variation, with recipes for brass, pads, sync leads and synth-pop chords.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, free, plugin, brass]
targets:
  plugin: { format: VST3, name: "OB-Xd", vendorUrl: "https://www.discodsp.com/obxd/" }
---

# discoDSP OB-Xd

## What it is for

A virtual analog synthesizer inspired by the big American polysynths of the early 1980s: two
oscillators per voice, a filter that sweeps between types and per-voice variation that makes
chords loose and wide. It suits synth-pop, synthwave, rock and R&B.

Choose it for that particular brass and pad sound. `nota-twin` and Nota Pentad are the built-in
analog polys. OB-Xf, a community successor of the same design, is in Nota's plug-in store (id
`ob-xf`) and is the better choice for a new project.

**Install:** free or low-cost, from discoDSP (discodsp.com); check the current licence terms
there. It is not in Nota's plug-in store, but its open-source successor OB-Xf is (id `ob-xf`).

## Signal flow

Oscillators 1 and 2 (saw or pulse, with sync and cross-modulation) and noise → mixer →
multimode filter, 12 or 24 dB → amplifier → output. A filter envelope, an amplitude envelope,
one LFO, and voice variation on pan, detune, cutoff and glide.

## Parameters that matter

discoDSP OB-Xd has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Cutoff, resonance and filter envelope amount.**
- **Oscillator 2 detune and pitch, cross-modulation, sync.**
- **Voice variation: detune, filter, portamento and level slop.**
- **Voice pan** — one control per voice; spread them for width.
- **Voice count, unison and legato mode.**

## Recipes

- **Brass chord:** two saws slightly detuned, cutoff a third open, filter envelope attack 30 ms
  and decay 500 ms, velocity to filter, voices panned alternately.
- **Wide pad:** pulse waves with LFO on pulse width, slow attack, `nota-chorus` and
  `nota-reverb` after it.
- **Sync lead:** sync on, envelope to oscillator 2 pitch, unison, portamento 80 ms.
- **Synthwave bass:** one saw and one pulse an octave apart, 24 dB, mono, `nota-delay` very
  low.

## Common mistakes

- **All variation at zero:** it becomes a plain digital synth. A little slop is the character.
- **Voice pan left spread on a bass:** the low end wanders. Centre it.
- **Expecting effects:** there are none inside; add Nota's.

## What to check

- `describe_device` → `identity.plugin` shows OB-Xd; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
