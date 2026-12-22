---
name: ezdrummer-3
description: How to use Toontrack EZdrummer 3 in Nota - presets, Bandmate and the grid editor, with recipes for songwriter demos, pop-rock, funk and soft ballad drums.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [drums, acoustic, songwriting, plugin, pop]
targets:
  plugin: { format: VST3, name: "EZdrummer 3", vendorUrl: "https://www.toontrack.com/product/ezdrummer-3/" }
---

# Toontrack EZdrummer 3

## What it is for

A songwriting drum instrument: finished-sounding kits, a groove library sorted by song part and
Bandmate, which suggests grooves from an audio or MIDI idea. It is quicker and lighter than
Superior Drummer 3, with less control of microphones.

Choose it for acoustic drums in a demo or a release where the preset sound fits. For programmed
electronic drums use Nota Rhythm.

**Install:** commercial, from Toontrack (toontrack.com) only. It is not in Nota's plug-in
store.

## Signal flow

MIDI note → drum and articulation → the preset's mixer channels and effects → stereo or
separate outputs. The internal song track can play grooves, or grooves can be dragged out as
MIDI.

## Parameters that matter

Toontrack EZdrummer 3 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Mixer levels** — kick, snare, hats, toms, overheads, ambience.
- **Preset effect amounts** — compression, tape, reverb.
- **Power hand** — moves the groove between hi-hat, ride and crash.
- **Amount and velocity** per instrument for a groove.

## Recipes

- **Demo in minutes:** use Bandmate on the guitar part, choose verse and chorus grooves, drag
  them to a Nota MIDI clip and edit the fills there.
- **Pop-rock chorus:** power hand to crash or ride, ambience up 3 dB, `nota-compressor` on the
  output.
- **Ballad:** cross-stick instead of snare, velocities under 80, hats closed.
- **Funk:** ghost notes on the snare at 25–40, hats with accents on the beat, ambience low.

## Common mistakes

- **The internal song track and a MIDI clip playing together:** drums flam. Clear one of them.
- **One groove looped for the whole song:** change the power hand and add a fill every 8 bars.
- **The preset already compressed and limited:** go lightly on the bus.

## What to check

- `describe_device` → `identity.plugin` shows EZdrummer 3; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
