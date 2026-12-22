---
name: analog-lab-pro
description: How to use Arturia Analog Lab Pro in Nota - browsing by sound type, macro controls and multis, with recipes for vintage keys, brass, pads and basses.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [keys, presets, vintage, plugin, synth]
targets:
  plugin: { format: VST3, name: "Analog Lab Pro", vendorUrl: "https://www.arturia.com/products/software-instruments/analoglab/overview" }
---

# Arturia Analog Lab Pro

## What it is for

A preset browser and player for Arturia's modelled vintage instruments: analog and digital
synthesizers, electric pianos, organs, string machines and pianos. It offers playing, macros
and effects, not deep editing, unless the matching V Collection instrument is also installed.

Choose it to find a finished vintage sound quickly. For an electric piano you can shape in
detail use `nota-keys`; for an analog poly, `nota-twin` or Nota Pentad.

**Install:** commercial, from Arturia (arturia.com) only. It is not in Nota's plug-in store.

## Signal flow

One or two presets (a multi can split or layer them) → macro controls Brightness, Timbre, Time
and Movement → two insert effects → delay and reverb sends → output.

## Parameters that matter

Arturia Analog Lab Pro has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Brightness, Timbre, Time, Movement** — four macros with the same names on every preset:
  filter, colour, envelope and modulation.
- **FX A and FX B amount, Delay and Reverb level.**
- **Part 1 and part 2 volume, and the split point** in a multi.
- **Master volume.**

## Recipes

- **Soul electric piano:** a suitcase-type preset, Brightness a little down, Reverb low,
  `nota-compressor` gently after it.
- **Synthwave brass:** a big analog poly preset, Time slightly up for a slower attack, Movement
  for chorus; automate Brightness into the chorus.
- **Split keyboard:** bass preset below C3, keys above it.
- **String-machine pad:** Movement up, high-pass at 200 Hz with `nota-eq-8`.

## Common mistakes

- **Searching by instrument model instead of type:** filter by type and character first.
- **Leaving preset reverb and delay on in every instance:** use one shared space in Nota.
- **Trying to edit oscillators here:** that needs the full instrument.

## What to check

- `describe_device` → `identity.plugin` shows Analog Lab Pro; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
