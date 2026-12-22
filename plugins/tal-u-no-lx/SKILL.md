---
name: tal-u-no-lx
description: How to use TAL-U-NO-LX in Nota - a precise Juno-60 model with chorus and arpeggiator, with recipes for pads, house chords, basses and arpeggios.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, juno, plugin, chords]
targets:
  plugin: { format: VST3, name: "TAL-U-NO-LX-V2", vendorUrl: "https://tal-software.com/products/tal-u-no-lx" }
---

# TAL-U-NO-LX

## What it is for

TAL's model of the Roland Juno-60: one oscillator with sub, a round filter that can
self-oscillate, a fast envelope and the stereo chorus with its slight noise. It is light on CPU
and is used across house, synth-pop, indie and lo-fi.

Choose it for an accurate Juno-60 and its presets. In Nota's store, Ultramaster KR-106 (id
`ultramaster-kr106`) is a free relative; `nota-twin` with `nota-chorus` is the built-in route.

**Install:** commercial, from TAL Software (tal-software.com) only. It is not in Nota's plug-in
store.

## Signal flow

DCO (saw + pulse + sub + noise) → high-pass → low-pass filter → amplifier → chorus 1, 2 or both
→ output. One envelope, one LFO with delay, and an arpeggiator with sync.

## Parameters that matter

TAL-U-NO-LX has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Filter cutoff, resonance, envelope amount and its polarity.**
- **Sub oscillator level; pulse width and its modulation.**
- **Envelope attack, decay, sustain, release.**
- **Chorus 1 and 2.**
- **Arpeggiator on, mode, range and host sync.**

## Recipes

- **Deep house chord:** minor ninth chords, saw plus sub, cutoff a third open, decay 400 ms,
  sustain low, chorus 1, `nota-delay` 3/16.
- **Arpeggio line:** arpeggiator up over 2 octaves synced to 1/16, resonance medium, automate
  the cutoff.
- **Dub stab:** short envelope, resonance up, into `nota-delay` with high feedback and
  `nota-reverb`.
- **Lo-fi pad:** slow attack, chorus 1 and 2 together, `nota-vintage` with a little wow.

## Common mistakes

- **The plug-in's arpeggiator together with `nota-arp`:** use one.
- **Resonance to maximum with sub on:** it self-oscillates and loses the bass.
- **Removing the chorus noise with a gate:** the noise is part of the sound and masked in a
  mix.

## What to check

- `describe_device` → `identity.plugin` shows TAL-U-NO-LX-V2; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
