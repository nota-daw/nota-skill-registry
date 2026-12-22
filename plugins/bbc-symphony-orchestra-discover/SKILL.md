---
name: bbc-symphony-orchestra-discover
description: How to use Spitfire's BBC Symphony Orchestra Discover in Nota - sections, articulations and dynamics, with recipes for film cues, string beds, brass hits and mock-ups.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [orchestral, strings, cinematic, free, plugin]
targets:
  plugin: { format: VST3, name: "BBC Symphony Orchestra", vendorUrl: "https://www.spitfireaudio.com/products/bbc-symphony-orchestra-discover" }
---

# Spitfire BBC Symphony Orchestra Discover

## What it is for

The entry edition of Spitfire's orchestra: every section of a symphony orchestra recorded in
one hall, with one microphone mix and the basic articulations. It is light enough to write a
full orchestral sketch on a laptop, and parts move to the larger editions later.

Choose it for orchestral writing. Nota has no built-in orchestra; for a single section of your
own samples use `nota-mosaic`.

**Install:** free of charge, from Spitfire Audio (spitfireaudio.com) through its app; check the
current terms there. It is not in Nota's plug-in store.

## Signal flow

One section per instance → articulation (long, short, tremolo, pizzicato and so on) → dynamics
layers → expression → hall sound in the samples → output.

## Parameters that matter

Spitfire BBC Symphony Orchestra Discover has no adapter profile in Nota yet. Find each control
below by name in the list `describe_device` returns and address it by its stable id; exact
names can differ between versions. What the plug-in does not expose is set in its own editor.

- **Dynamics (CC 1)** — tone and loudness of sustained notes.
- **Expression (CC 11)** — fine volume shaping.
- **Articulation** — by key switch or in the window.
- **Reverb and release.**

## Recipes

- **String bed:** basses, celli, violas and violins on separate tracks in open voicing: wide
  gaps low, closer above; one dynamics curve per phrase with small differences.
- **Brass hit:** horns and trombones short, trumpets an octave up, timpani on the root, all at
  velocity 100–120.
- **Quiet cue:** solo woodwind melody over tremolo strings at low dynamics.
- **Pop strings:** violins in octaves with short notes in 1/8, `nota-eq-8` high-pass at 200 Hz.

## Common mistakes

- **Block chords from one patch:** write lines for each section instead.
- **Dynamics left at one value:** the orchestra sounds like a keyboard.
- **Long notes late against the drums:** start them 60–120 ms early.
- **More hall on top:** the room is recorded. Use only a little `nota-chamber` to join other
  sounds to it.

## What to check

- `describe_device` → `identity.plugin` shows BBC Symphony Orchestra; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
