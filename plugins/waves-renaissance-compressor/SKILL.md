---
name: waves-renaissance-compressor
description: How to use Waves Renaissance Compressor in Nota - an easy compressor with opto and electro modes, with recipes for vocals, bass, drums, buses and gentle expansion.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, vocal, mixing, plugin, bass]
targets:
  plugin: { format: VST3, name: "RCompressor Stereo", vendorUrl: "https://www.waves.com/plugins/renaissance-compressor" }
---

# Waves Renaissance Compressor

## What it is for

A simple, reliable mixing compressor (RCompressor): automatic release, two release behaviours,
a warm or smooth tone and a built-in output limiter that prevents overs.

Choose it if you know its response. `nota-compressor` has the same functions with more
characters.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → threshold and ratio (below 1:1 expands) → opto or electro release → warm or smooth
output stage → soft limiter → gain.

## Parameters that matter

Waves Renaissance Compressor has no adapter profile in Nota yet. Find each control below by
name in the list `describe_device` returns and address it by its stable id; exact names can
differ between versions. What the plug-in does not expose is set in its own editor.

- **Threshold, ratio and gain.**
- **Attack and release, with ARC** — automatic release control.
- **Opto or electro** — opto slows its release near zero reduction, electro speeds it up.
- **Warm or smooth** — low harmonics or none.

## Recipes

- **Vocal:** electro, ARC on, 3:1, attack 10 ms, 4–6 dB.
- **Bass:** opto, warm, 4:1, attack 20 ms, 5 dB.
- **Drum loop:** electro, 4:1, attack 25 ms, release 100 ms, 4 dB.
- **Flat old recording:** ratio slightly under 1:1 to restore 2 dB of movement.

## Common mistakes

- **Its limiter working unnoticed:** too much gain turns into limiting. Lower gain.
- **Opto on fast percussion:** the level recovers too late.
- **Warm on everything:** low mids build up over many tracks.

## What to check

- `describe_device` → `identity.plugin` shows RCompressor Stereo; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
