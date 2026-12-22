---
name: u-he-diva
description: How to use u-he Diva in Nota - picking oscillator and filter models, keeping its CPU use in check, and recipes for analog basses, brass, pads and leads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, plugin, bass, pad]
targets:
  plugin: { format: VST3, name: "Diva", vendorUrl: "https://u-he.com/products/diva/" }
---

# u-he Diva

## What it is for

A virtual analog synthesizer built from interchangeable modules: oscillators, filters and
envelopes modelled on several classic hardware families, mixed freely in one voice. Its filters
behave like circuits when pushed, which is why it is chosen for warm basses, brass and pads
that sit in a mix without much processing.

Choose it over Nota Volt or `nota-twin` when the drive and resonance character of the filter is
the point of the sound. For a plain saw bass or a layered pad in a busy project the built-ins
cost far less CPU.

**Install:** commercial, from u-he (u-he.com) only. It is not in Nota's plug-in store.

## Signal flow

Oscillator module → mixer and high-pass (or feedback) stage → main filter module → amplifier →
two effect slots → output. Envelope 1 usually shapes the amplifier and envelope 2 the filter.
Two LFOs and a small modulation section drive pitch, pulse width and cutoff.

## Parameters that matter

u-he Diva has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Oscillator model** — sets which waveforms and mix controls exist. Choose it first; changing
  it later changes the patch.
- **Filter model, cutoff, resonance and envelope amount** — the ladder model is thick and loses
  bass with resonance; the cascade and Sallen-Key style models are cleaner or more aggressive.
- **Accuracy** — draft, fast, great or divine. Audible mostly with high resonance and fast
  filter modulation.
- **Voices, stack and voice drift** — polyphony, unison and per-voice detune.

## Recipes

- **Analog bass:** triple oscillator model, two saws at the same octave a few cents apart and
  one square an octave lower, ladder filter at 24 dB, cutoff low, filter envelope decay 200–400
  ms, mono with short glide.
- **Brass stab:** two saws, filter envelope attack 20–60 ms, decay around 400 ms, medium
  amount, velocity to cutoff; play chords in the middle register.
- **Warm pad:** a single-oscillator chorus-synth model with pulse width modulation, slow
  attack, long release, the built-in chorus on; put `nota-chamber` on a send.
- **Acid line:** the bite-style filter with high resonance, short decay, mono with glide only
  on overlapping notes.

## Common mistakes

- **Working in the divine accuracy mode:** compose in draft or fast, render in great or divine,
  or freeze the track.
- **Stacking voices on a bass:** unison widens the low end. Keep it to one voice and set
  `nota-utility.Mono Below` after it.
- **Too many release tails:** long releases with 16 voices are the most common cause of
  dropouts.

## What to check

- `describe_device` → `identity.plugin` shows Diva; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The CPU meter while the densest chord plays; lower the accuracy or voice count before
  changing the sound.
