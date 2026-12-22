---
name: output-portal
description: How to use Output Portal in Nota - granular processing with macros and an XY pad, with recipes for vocal textures, guitar clouds, rhythmic keys and transitions.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [granular, texture, modulation, sound-design, plugin]
targets:
  plugin: { format: VST3, name: "Portal", vendorUrl: "https://output.com/products/portal" }
---

# Output Portal

## What it is for

A granular effect that cuts incoming audio into grains and plays them back with changed pitch,
time, size and density, tuned to a scale and synced to tempo. It makes textures from any sound
without complicated settings.

Choose it to granulate a live track. For a file, Nota Grain is an instrument that does this;
`nota-chamber` with shimmer makes softer clouds.

**Install:** commercial, from Output (output.com) only. It is not in Nota's plug-in store.

## Signal flow

Input buffer → grain engine (size, density, pitch, stretch, delay) → two LFOs or envelopes →
effects (filter, chorus, distortion, bit reduction, delay, reverb, compressor) → dry/wet.

## Parameters that matter

Output Portal has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Macros 1 and 2, and the XY pad** — meant for automation.
- **Dry/wet.**
- **Grain size and density.**
- **Pitch and its scale snapping.**
- **Grain delay and feedback.**

## Recipes

- **Vocal texture:** pitch set to octaves and fifths, dry/wet 30 %, reverb in the plug-in off.
- **Guitar cloud:** large grains, high density, 100 % wet on a return, high-pass 250 Hz.
- **Rhythmic electric piano:** short synced grains at 1/16, mix 40 %.
- **Transition:** macro 1 from 0 to full over two bars before a drop.

## Common mistakes

- **100 % wet on a lead:** the words and rhythm are gone.
- **Scale left in another key:** set root and scale to the song.
- **On the drum bus continuously:** the groove blurs. Automate short moments.

## What to check

- `describe_device` → `identity.plugin` shows Portal; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
