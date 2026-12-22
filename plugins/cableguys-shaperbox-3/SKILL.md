---
name: cableguys-shaperbox-3
description: How to use Cableguys ShaperBox 3 in Nota - drawn, tempo-synced effects per band, with recipes for ducking, gates, filter rhythm, stutters and moving pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [multi-fx, sidechain, rhythm, modulation, plugin]
targets:
  plugin: { format: VST3, name: "ShaperBox 3", vendorUrl: "https://www.cableguys.com/shaperbox" }
---

# Cableguys ShaperBox 3

## What it is for

A rack of shapers (volume, filter, time, drive, noise, crush, pan, width, compressor, liquid,
reverb and others, depending on what is owned), each driven by a curve you draw, with up to
three bands and triggers from tempo, MIDI or audio.

Choose it for several synced effects drawn in one place. `nota-shutter` patterns do volume,
`nota-auto-filter` and `nota-orbit` move filter and pan, and `nota-beat-repeat` does stutters.

**Install:** commercial, from Cableguys (cableguys.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input → shapers in the chosen order, each with band split, its curve, an envelope follower and
mix → output.

## Parameters that matter

Cableguys ShaperBox 3 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Shaper mix and on/off.**
- **Curve length** — 1/32 to many bars.
- **Band crossover.**
- **Trigger mode** — free, MIDI or audio.
- **The main amount of each shaper** — volume depth, cutoff, drive.

## Recipes

- **Ducking:** volume shaper at 1/4, low band to zero for 80 ms and higher bands only halfway.
- **Trance gate:** 1/16 pattern on a pad with soft edges.
- **Growl motion:** filter shaper 1/8, drive shaper following the same curve.
- **Tape stop and stutter:** time shaper with a one-bar curve on the last bar only.

## Common mistakes

- **Curve drawings expected in the parameter list:** a curve is edited only in the window.
  Automate mix and length instead.
- **Hard vertical edges:** clicks. Round them.
- **Ducking tied to tempo when the kick pattern is broken:** use the audio or MIDI trigger.

## What to check

- `describe_device` → `identity.plugin` shows ShaperBox 3; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
