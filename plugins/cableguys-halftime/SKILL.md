---
name: cableguys-halftime
description: How to use Cableguys HalfTime in Nota - instant slow-motion loops, with recipes for trap melodies, drum fills, bass textures, transitions and resampling.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [half-speed, hip-hop, trap, sound-design, plugin]
targets:
  plugin: { format: VST3, name: "HalfTime", vendorUrl: "https://www.cableguys.com/halftime" }
---

# Cableguys HalfTime

## What it is for

A one-purpose effect that slows incoming audio in a repeating loop, half speed by default, so
pitch falls an octave and the rhythm stretches. It turns a plain melody into a dark trap or
ambient part.

Choose it for live, one-click half speed. Without it, load the rendered loop into
`nota-sampler` and play it an octave below its root: pitch and speed both halve.
`nota-beat-repeat` covers shorter repeats.

**Install:** commercial, from Cableguys (cableguys.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input is recorded for the loop length → played back slower with crossfades at the loop points →
optional band limits and fade in or out → mix → output.

## Parameters that matter

Cableguys HalfTime has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Loop length** — from short divisions to several bars.
- **Speed** — 2x is an octave lower; more steps go further.
- **Mix and fade.**
- **Band range** — keep lows or highs untouched.
- **Smoothing** at loop points.

## Recipes

- **Trap melody:** a bell or piano loop, 2x, one bar, `nota-reverb` after it, then a new 808
  under it.
- **Fill:** automate it on for the last half bar before the drop.
- **Texture:** 4x on a vocal phrase, low-pass, −18 dB.
- **Drums:** only above 200 Hz, so that the kick stays on time.

## Common mistakes

- **On a finished bass line:** it becomes an octave too low to hear.
- **Bouncing from the middle of a loop:** start rendering at the loop boundary.
- **Harmony changes inside the loop:** half of the chords are skipped. Match the loop length to
  the progression.

## What to check

- `describe_device` → `identity.plugin` shows HalfTime; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
