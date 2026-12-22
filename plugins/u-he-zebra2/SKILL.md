---
name: u-he-zebra2
description: How to use u-he Zebra2 in Nota - its lane grid, XY pads and spectral oscillators, with recipes for film pads, plucked strings, pulses and leads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, modular, cinematic, plugin, pad]
targets:
  plugin: { format: VST3, name: "Zebra2", vendorUrl: "https://u-he.com/products/zebra-legacy/" }
---

# u-he Zebra2

## What it is for

A wireless modular synthesizer: modules appear in a grid of four lanes when you use them and
disappear when you do not. Drawn spectral waveforms, comb filters and FM give it a wide range,
and film composers use it for pulses, drones and organic plucks. The larger ZebraHZ version
adds more filters.

Choose it when the sound needs an unusual structure such as comb-filter strings, or four XY
pads of expression. For normal subtractive patches Nota Volt is quicker.

**Install:** commercial, from u-he (u-he.com) only. It is not in Nota's plug-in store.

## Signal flow

Oscillators, noise, FM oscillators, filters, comb filters, shapers and ring modulators sit in
four vertical lanes, processed top to bottom; lanes can feed each other → lane mixer → effects
grid with two sends → output.

## Parameters that matter

u-he Zebra2 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **XY pads 1–4** — each axis can move many controls. They are what factory presets are meant
  to be played with.
- **Filter (VCF) and cross-modulation filter (XMF) cutoff.**
- **Oscillator wave position and the spectral effect amounts.**
- **Envelope 1 attack and release; the multi-stage envelopes** for rhythms.

## Recipes

- **Film pulse:** a multi-stage envelope looped to the tempo on the filter cutoff, low notes,
  `nota-chamber` on a send; automate an XY pad over the scene.
- **Plucked string:** a short noise burst into a comb filter tuned to the note, damping to
  taste, no sustain on the exciter.
- **Slow drone:** two spectral oscillators a fifth apart, slow LFO on the wave position, long
  attack and release.
- **Glass lead:** FM oscillator with a low modulation depth, mono, glide 60 ms.

## Common mistakes

- **Missing the second half of a patch:** scroll the lanes; effects and extra envelopes live on
  their own pages.
- **Automating hidden controls instead of the pads:** the pads are mapped for musical ranges.
- **Comb filters with high feedback and a loud exciter:** levels jump. Put `nota-ceiling` after
  it while designing.

## What to check

- `describe_device` → `identity.plugin` shows Zebra2; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
