---
name: phase-plant
description: How to use Kilohearts Phase Plant in Nota - stacking generators, Snapin effect lanes and deep modulation, with recipes for basses, growls, plucks and risers.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, modular, sound-design, plugin, bass]
targets:
  plugin: { format: VST3, name: "Phase Plant", vendorUrl: "https://kilohearts.com/products/phase_plant" }
---

# Kilohearts Phase Plant

## What it is for

A semi-modular synthesizer that starts empty: you add as many generators (analog, wavetable,
sample, granular, noise), effects and modulators as the sound needs. Audio-rate modulation
between generators makes it a favourite for bass music and sound design.

Choose it for complex, layered sound design. For a sound that is one oscillator and one filter,
Nota Volt is faster; for simple FM, Nota Operator.

**Install:** commercial, from Kilohearts (kilohearts.com) only. It is not in Nota's plug-in
store.

## Signal flow

Generators, processed top to bottom in groups (a generator can modulate the phase, frequency or
level of the ones below it) → up to three effect lanes in series or parallel, filled with
Snapins → master output. Modulators at the bottom can target any control, including other
modulators.

## Parameters that matter

Kilohearts Phase Plant has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Macros 1–8** — the only controls that mean the same thing across presets. Automate these.
- **Generator level and output routing** — which lane each source goes to.
- **Lane mix and gain**, and the poly setting of lanes 1 and 2 (effects per voice).
- **Master pitch, unison and glide.**

## Recipes

- **Growl bass:** a wavetable generator phase-modulated by a sine at the same pitch, group
  output to lane 1 with distortion then a formant or comb filter Snapin; one macro on the
  modulation depth and filter together, automated in 1/8 steps.
- **Clean sub under it:** a separate sine generator sent straight to the master so the
  distortion never touches it.
- **Granular pluck:** a granular generator on a short sample, decay 250 ms, random grain
  position, small delay in lane 3.
- **Riser:** noise through a band-pass Snapin, one macro on cutoff, level and reverb mix over 8
  bars.

## Common mistakes

- **Expecting an audible sound from an empty instance:** add a generator and route it to an
  output.
- **Per-voice lanes everywhere:** every voice runs its own copy of the effects. Use them only
  where it is audible.
- **Distorting the sub with the rest:** route it around the lanes.

## What to check

- `describe_device` → `identity.plugin` shows Phase Plant; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The parameter list after loading a preset: generators are dynamic, so ids found in one preset
  may not mean the same in another.
