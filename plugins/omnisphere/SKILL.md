---
name: omnisphere
description: How to use Spectrasonics Omnisphere in Nota - patches, multis and layers, the Orb and macro controls, with recipes for cinematic pads, keys, plucks and textures.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, sample-based, cinematic, plugin, pad]
targets:
  plugin: { format: VST3, name: "Omnisphere", vendorUrl: "https://www.spectrasonics.net/products/omnisphere/" }
---

# Spectrasonics Omnisphere

## What it is for

A very large sample-based and synthesis instrument. A patch layers sampled sources with
wavetable, granular, FM and ring modulation processing, and the library ranges from acoustic
recordings to pads and pulses. It is a standard for film, trap, R&B and pop textures.

Choose it when the source itself matters: a bowed or prepared instrument, a choir pad, a
recorded texture. For a synthetic pad, `nota-twin` or Nota Aurora with `nota-chamber` works
without a library of many gigabytes.

**Install:** commercial, from Spectrasonics (spectrasonics.net) only. It is not in Nota's
plug-in store.

## Signal flow

Up to four layers, each with an oscillator (sample or synthesis) → layer filter → layer
amplifier and effects → common patch effects. A multi holds eight parts, each on its own MIDI
channel, with mixer sends and master effects after them.

## Parameters that matter

Spectrasonics Omnisphere has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Layer levels and mutes** — the quickest way to simplify a patch that is too big for the
  mix.
- **Filter cutoff and resonance** per layer, and the envelope attack and release.
- **Orb position** — a performance macro that moves many controls at once.
- **Part level, pan and MIDI channel** in a multi.

## Recipes

- **Cinematic bed:** a two-layer patch, one tonal and one textural, attack 1–2 s, low-pass
  around 3 kHz; record a slow Orb movement as automation.
- **Trap bell or pluck:** a bright mallet or bell source, release 400 ms, patch reverb lowered,
  `nota-delay` at 1/8 dotted.
- **Underscore pulse:** a rhythmic patch with the arpeggiator synced, high-passed at 150 Hz so
  the bass and kick keep their place.
- **Hybrid piano:** a soft piano in layer A and a quiet pad in layer B with a slower attack.

## Common mistakes

- **Using a patch exactly as it loads:** many are full-range and drenched in reverb. Turn off
  layers and effects until it fits.
- **Building the whole song in one multi:** separate tracks are easier to mix, freeze and
  automate.
- **Judging before the samples have loaded:** large patches stream from disk and the first
  notes may be incomplete.

## What to check

- `describe_device` → `identity.plugin` shows Omnisphere; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The library path: an error about missing soundsources means the data folder is not linked on
  this computer.
