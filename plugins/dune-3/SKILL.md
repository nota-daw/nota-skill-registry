---
name: dune-3
description: How to use Synapse Audio DUNE 3 in Nota - per-voice unison modulation, two layers and strong filters, with recipes for wide leads, basses and moving pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, plugin, lead, pad]
targets:
  plugin: { format: VST3, name: "DUNE 3", vendorUrl: "https://www.synapse-audio.com/dune3.html" }
---

# Synapse Audio DUNE 3

## What it is for

A hybrid synthesizer with virtual analog, wavetable and FM oscillators. Its distinguishing
feature is differential unison: every unison voice can have its own settings in the modulation
matrix, so one note can be a chord, a stereo spread or a small ensemble. Two complete layers
can be stacked or split.

Choose it for very wide, detailed leads and pads where each unison voice should differ. For
ordinary unison, Nota Volt or Nota Aurora is simpler.

**Install:** commercial, from Synapse Audio (synapse-audio.com) only. It is not in Nota's
plug-in store.

## Signal flow

Per layer: oscillators 1–3 (oscillators 1 and 2 are stacks) with noise and ring modulation →
filter 1 and filter 2 with drive → amplifier → layer effects. Both layers → master output.
Envelopes, multi-segment envelopes and LFOs work per voice.

## Parameters that matter

Synapse Audio DUNE 3 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Oscillator type, stack size and detune** — the width before unison.
- **Unison voices** and the per-voice rows in the matrix.
- **Filter type, cutoff, resonance and drive.**
- **Layer A and B level** and the layer mode (single, stack or split).

## Recipes

- **Wide lead:** oscillator 1 as a saw stack, unison 4 with alternating pan per voice in the
  matrix, light filter drive, short plate-like reverb from `nota-reverb`.
- **One-note chord:** unison 4 with voice pitches 0, +3 or +4, +7 and +12 semitones; play
  single notes for stabs.
- **Bass:** unison 1, one saw and one sine an octave lower, ladder-type low-pass with drive,
  mono.
- **Moving pad:** wavetable oscillator with a slow multi-segment envelope on the position,
  layer B an octave higher and quieter.

## Common mistakes

- **Large stack, high unison and long release together:** voice counts multiply and CPU
  follows.
- **Writing full chords for a patch that already plays a chord per note:** check the unison
  pitches first.
- **Editing only layer A** when the preset is stacked: half the sound does not change.

## What to check

- `describe_device` → `identity.plugin` shows DUNE 3; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
