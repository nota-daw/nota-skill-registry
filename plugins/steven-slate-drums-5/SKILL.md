---
name: steven-slate-drums-5
description: How to use Steven Slate Drums 5.5 (paid or the free edition) in Nota - hard-hitting mixed kits, with recipes for rock, metal, pop and hybrid drums and free-kit limits.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [drums, acoustic, rock, metal, plugin]
targets:
  plugin: { format: VST3, name: "SSDSampler5", vendorUrl: "https://stevenslatedrums.com/ssd5" }
---

# Steven Slate Drums 5.5

## What it is for

Drum samples recorded and processed for heavy, radio-ready rock and metal. Kits sound mixed on
load. The free edition has a small kit with the same player and is a good first acoustic drum
plug-in.

Choose it when drums must cut through dense guitars without much mixing. For electronic drums
use Nota Rhythm; for quieter styles use a more natural library.

**Install:** commercial, from Steven Slate Drums (stevenslatedrums.com), with a free edition
that has a reduced kit. Neither is in Nota's plug-in store.

## Signal flow

MIDI note → instrument cell with velocity layers and round-robins → close, overhead and room
mix → internal mixer → stereo or separate outputs.

## Parameters that matter

Steven Slate Drums 5.5 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Cell volume, pan, tuning, attack and release.**
- **Overhead and room levels** — the size of the kit.
- **Velocity response** — dynamics curve per instrument.
- **Output routing** per mixer channel.

## Recipes

- **Modern rock:** rooms up 2–3 dB in choruses, `nota-compressor` glue 2:1 on the drum track,
  `nota-eq-8` a cut around 400 Hz.
- **Metal kicks:** kick release short, velocities 105–120, hats and cymbals 6 dB lower than you
  think.
- **Pop hybrid:** its snare layered with an electronic clap from Nota Rhythm.
- **Free kit, less recognizable:** retune kick and snare by 1–2 semitones and change the room
  balance.

## Common mistakes

- **Adding heavy compression to finished samples:** the attack disappears.
- **Wrong note map from another drum plug-in:** choose the matching map in its settings, or
  remap the notes.
- **Cymbals at full velocity on every beat:** they mask the vocal and the guitars.

## What to check

- `describe_device` → `identity.plugin` shows SSDSampler5; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
