---
name: vital
description: How to use Vital, the free spectral wavetable synth, in Nota - warping, stereo unison and visual modulation, with recipes for basses, supersaws, plucks and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, free, plugin, bass]
targets:
  plugin: { format: VST3, name: "Vital", vendorUrl: "https://vital.audio/" }
---

# Vital

## What it is for

A wavetable synthesizer by Matt Tytel with three wavetable oscillators, a sample source, two
filters and drag-and-drop modulation drawn on every control. Spectral warping can change a
wavetable's harmonics without a new table. The basic version is free; paid tiers add wavetables
and presets.

Choose it for modern bass, future bass and sound design when no paid synth is available. Nota
Aurora covers simpler wavetable sounds, and the project then needs no plug-in.

**Install:** the basic version is free, from Vital Audio (vital.audio) with an account; paid
tiers add content. The official builds are not in Nota's plug-in store.

## Signal flow

Oscillators 1–3 and the sample source, each routed to filter 1, filter 2, both or straight to
the effects → filters (serial or parallel) → effects chain in any order → output. Envelope 1 is
the amplitude; more envelopes, LFOs with drawn shapes and random sources modulate anything.

## Parameters that matter

Vital has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Oscillator wave frame** — the position in the table; the main tone control.
- **Unison voices and detune**, and the frame spread between voices.
- **Spectral morph and distortion (warp) type and amount** per oscillator.
- **Filter 1 and 2 cutoff, resonance, drive and blend.**
- **Macros 1–4** — automate these.

## Recipes

- **Future bass chord:** oscillator 1 saw with 7 voices, oscillator 2 an octave up, an LFO
  shape at 1/8 on level and cutoff together, `nota-shutter` ducking after it.
- **Growl:** a vocal-like table, warp by sync or bend with an LFO at 1/4, filter 2 as formant
  or comb, distortion then multiband compression in the effects.
- **Sub with top:** oscillator 1 sine, one voice, sent directly to the output; the rest
  filtered above 120 Hz.
- **Glass pluck:** spectral morph on harmonic stretch, decay 250 ms, reverb small.

## Common mistakes

- **16 unison voices on three oscillators:** phasey, quiet in mono and heavy on CPU.
- **Multiband compression in Vital and Nota Prism on the same track:** the noise floor rises
  and the sound flattens.
- **Random phase on a bass:** set phase randomization to zero.

## What to check

- `describe_device` → `identity.plugin` shows Vital; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
