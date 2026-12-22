---
name: ozone-imager-2
description: How to use the free iZotope Ozone Imager 2 in Nota - width and stereoize with metering, with recipes for synths, buses, mono sources and mono-safe masters.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [stereo, width, mastering, free, plugin]
targets:
  plugin: { format: VST3, name: "Ozone Imager 2", vendorUrl: "https://www.izotope.com/en/products/ozone-imager.html" }
---

# iZotope Ozone Imager 2

## What it is for

A free single-band stereo width tool with a vectorscope and correlation meter. Stereoize makes
a mono source wide.

Choose it for the visual meters. `nota-utility` has width, mono below a frequency and metering
with named values, and is safer on low end.

**Install:** free of charge, but only from iZotope (izotope.com); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → width by mid/side level → optional stereoize (two modes: delay-based or decorrelation)
→ meters → output.

## Parameters that matter

iZotope Ozone Imager 2 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Width** — −100 mono, 0 unchanged, +100 widest.
- **Stereoize on, mode and amount.**
- **Meter view** — polar sample, polar level or Lissajous.

## Recipes

- **Backing vocals:** width +30.
- **Mono synth:** stereoize mode II, small amount, bass filtered out.
- **Narrow verse, wide chorus:** automate width −20 to +15 on the synth bus.
- **Check a mix:** width −100 for a moment to hear the mono balance.

## Common mistakes

- **Widening the full master:** kick and bass lose the centre. The free version has no bands;
  use `nota-utility.Mono Below` after it.
- **Correlation below zero for long:** parts vanish in mono.
- **Stereoize on a lead vocal:** it loses focus.

## What to check

- `describe_device` → `identity.plugin` shows Ozone Imager 2; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Mono compatibility with `nota-utility.Channel Mode` or width at zero.
