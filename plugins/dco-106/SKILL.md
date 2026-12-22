---
name: dco-106
description: How to use Cherry Audio DCO-106 in Nota - Juno-style chorus sounds with unison and chord memory, with recipes for pads, basses, plucks and synthwave chords.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, juno, plugin, pad]
targets:
  plugin: { format: VST3, name: "DCO-106", vendorUrl: "https://cherryaudio.com/products/dco-106" }
---

# Cherry Audio DCO-106

## What it is for

An emulation of the Roland Juno-106: one oscillator per voice with saw, pulse, sub and noise at
once, a smooth filter and the famous stereo chorus. It adds unison, chord memory, an
arpeggiator, delay and reverb. It gets a finished sound with very few controls.

Choose it when the project needs that chorus and simplicity. Nota's store has a free
alternative in the same family, Ultramaster KR-106 (id `ultramaster-kr106`); `nota-twin` with
`nota-chorus` comes near.

**Install:** commercial, from Cherry Audio (cherryaudio.com) only. It is not in Nota's plug-in
store.

## Signal flow

One DCO (saw + pulse + sub + noise) → stepped high-pass → 24 dB low-pass → amplifier (envelope
or gate) → chorus I, II or both → delay and reverb → output. One envelope and one LFO serve
everything.

## Parameters that matter

Cherry Audio DCO-106 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **VCF frequency, resonance, envelope amount and keyboard tracking.**
- **Sub level, pulse width and its modulation source.**
- **High-pass step** — position 0 boosts the bass, higher ones thin it.
- **Envelope attack, decay, sustain, release.**
- **Chorus I and II.**

## Recipes

- **Classic pad:** saw and pulse with LFO width modulation, cutoff around half, attack 600 ms,
  release 1.5 s, chorus I.
- **Bass:** saw plus full sub, cutoff low, envelope amount medium, mono unison off, chorus off.
- **Pluck:** no sustain, decay 300 ms, envelope to cutoff, chorus II, `nota-delay` after it.
- **Rave chord:** store a minor seventh in chord memory and play single notes.

## Common mistakes

- **Chorus on the bass:** it takes the low end out of the centre.
- **Looking for a second oscillator:** thickness comes from sub, chorus and unison.
- **High-pass at 0 for every part:** pads then fight the kick and bass.

## What to check

- `describe_device` → `identity.plugin` shows DCO-106; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
