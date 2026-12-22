---
name: fabfilter-saturn-2
description: How to use FabFilter Saturn 2 in Nota - multiband saturation with modulation, with recipes for bass, drums, masters, synth movement and rhythmic distortion.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [saturation, multiband, distortion, modulation, plugin]
targets:
  plugin: { format: VST3, name: "FabFilter Saturn 2", vendorUrl: "https://www.fabfilter.com/products/saturn-2-multiband-distortion-saturation-plug-in" }
---

# FabFilter Saturn 2

## What it is for

A multiband distortion with up to six bands, each with its own style (tube, tape, transformer,
amp, foldback, rectify and more), drive, dynamics, feedback, tone and mix, and extensive
modulation. It does subtle mastering warmth as well as sound design.

Choose it for different dirt per band with modulation. `nota-forge` in its multiband routing
covers three bands with an LFO and envelope.

**Install:** commercial, from FabFilter (fabfilter.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → crossovers → per band: dynamics → drive and style → feedback → tone → level and mix →
sum → output. LFOs, envelopes, followers and MIDI modulate anything.

## Parameters that matter

FabFilter Saturn 2 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Band crossover frequency.**
- **Band style, drive, mix and level.**
- **Band dynamics** — negative expands, positive compresses.
- **Feedback amount and frequency.**
- **Global mix, output, high-quality mode.**

## Recipes

- **Bass:** below 100 Hz clean, 100–800 Hz warm tube at 30 %, above it an amp style at 15 %.
- **Drums:** highs with tape and dynamics −2 to soften, mids transformer 25 %.
- **Master:** one band, subtle tape or tube, 5–10 %.
- **Moving synth:** follower on the drive of the middle band, LFO 1/8 on tone.

## Common mistakes

- **Six bands from the start:** begin with one.
- **High quality live on many tracks:** use it at render.
- **Feedback plus drive high:** loud whistles. Put `nota-ceiling` after it.

## What to check

- `describe_device` → `identity.plugin` shows FabFilter Saturn 2; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
