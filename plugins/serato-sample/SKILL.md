---
name: serato-sample
description: How to use Serato Sample in Nota - finding chops, key and tempo matching and stem separation, with recipes for boom-bap chops, vocal flips and drum loops.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [sampler, hip-hop, chop, plugin, stems]
targets:
  plugin: { format: VST3, name: "Serato Sample", vendorUrl: "https://serato.com/sample" }
---

# Serato Sample 2

## What it is for

A sampling instrument for whole songs and loops: it detects key and tempo, suggests cue points
across the pads, time-stretches with high quality and, from version 2, separates vocals,
melody, bass and drums. It is fast for hip-hop, house and pop flips.

Choose it when speed matters in digging through full records. `nota-sampler` handles one sound,
slicing an audio clip onto a drum rack handles a loop, and Nota has its own stem separation.

**Install:** commercial, from Serato (serato.com) only. It is not in Nota's plug-in store.

## Signal flow

Audio file → optional stem selection → pads (cue points) with key shift, time-stretch, filter,
attack, release and level per pad → output, or separate outputs. MIDI notes trigger the pads;
keyboard mode plays one pad across the keys.

## Parameters that matter

Serato Sample 2 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Key shift and tempo** — global, or per pad.
- **Pad start point, attack, release and level.**
- **Filter** — high-pass or low-pass on each pad.
- **Mono or poly playback** — mono makes one chop cut the previous one.
- **Stem buttons** — vocals, melody, bass, drums.

## Recipes

- **Boom-bap chops:** find 16 cue points, mono, release short, play a new order at 88–92 BPM,
  `nota-vintage` after it and a separate bass line under a 120 Hz high-pass.
- **Vocal flip:** vocals only, keyboard mode on one syllable, attack 5 ms, `nota-delay` 1/8.
- **House loop:** drums removed from the sample, stretched to the project tempo, your own kick
  under it.
- **Drum break:** drums only, slice at the kick and snare, layer with a drum rack.

## Common mistakes

- **Leaving the sample's bass under a new bass line:** high-pass it or turn the bass stem off.
- **Shifting a full mix more than about 4 semitones:** artefacts become the sound. Shift stems
  instead.
- **Copyright:** a recognizable sample needs clearance before release. Say so to the user.

## What to check

- `describe_device` → `identity.plugin` shows Serato Sample; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
