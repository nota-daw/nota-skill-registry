---
name: sylenth1
description: How to use LennarDigital Sylenth1 in Nota - its two-part structure, unison and filters, with recipes for trance supersaws, plucks, basses and house chords.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, trance, plugin, lead]
targets:
  plugin: { format: VST3, name: "Sylenth1", vendorUrl: "https://www.lennardigital.com/sylenth1/" }
---

# LennarDigital Sylenth1

## What it is for

A light virtual analog synthesizer with two parts, A and B, each holding two oscillators with
up to eight unison voices. Its smooth filters and clean unison made it a standard for trance,
progressive house and EDM leads, plucks and chords.

Choose it for classic trance and big-room presets, or for very dense unison at low CPU cost.
Nota Volt covers one or two detuned saws, and `nota-twin` covers a wider analog poly.

**Install:** commercial, from LennarDigital (lennardigital.com) only. It is not in Nota's
plug-in store.

## Signal flow

Part A (oscillators A1, A2 → filter A) and part B (oscillators B1, B2 → filter B) → filter
control, which offsets both filters together → mixer → effects in a fixed order (arpeggiator
before the voices; distortion, phaser, chorus, EQ, delay, reverb, compressor after them) →
output. There are two amplitude envelopes, two modulation envelopes and two LFOs.

## Parameters that matter

LennarDigital Sylenth1 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Voices, detune, stereo and retrig** per oscillator — the supersaw controls.
- **Filter control cutoff and resonance** — one control that moves both parts. Automate this
  for build-ups.
- **Modulation envelope 1 decay and amount to cutoff** — pluck shape.
- **Polyphony and mono/legato**, and the portamento time.

## Recipes

- **Supersaw lead:** A1 and A2 saws with 8 voices, detune 2–3, stereo full, B1 the same an
  octave up at a lower level; reverb inside off, `nota-reverb` on a send.
- **Trance pluck:** the same oscillators, amp decay 300 ms with no sustain, modulation envelope
  to cutoff with a 200 ms decay; `nota-delay` at 3/16.
- **Offbeat bass:** one saw and one square with one voice each, retrig on, short decay,
  low-pass at 24 dB.
- **Progressive build:** automate the filter control cutoff from 200 Hz to open over 16 bars
  and raise `nota-reverb.Decay` with it.

## Common mistakes

- **Eight voices on every oscillator for every sound:** width everywhere means nothing is wide.
- **Retrig off on basses:** each note starts at a different phase and the level jumps.
- **Leaving the internal reverb and delay on** under several layers: the drop turns to mud.

## What to check

- `describe_device` → `identity.plugin` shows Sylenth1; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
