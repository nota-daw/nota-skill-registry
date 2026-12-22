---
name: kontakt-8
description: How to use Native Instruments Kontakt 8 in Nota - loading libraries, MIDI channels and outputs, key switches and memory, with recipes for strings, pianos and layered parts.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [sampler, orchestral, plugin, keys, drums]
targets:
  plugin: { format: VST3, name: "Kontakt 8", vendorUrl: "https://www.native-instruments.com/en/products/komplete/samplers/kontakt-8/" }
---

# NI Kontakt 8

## What it is for

The sampler that most commercial sample libraries are made for: orchestras, pianos, guitars,
drums and experimental instruments. It is a player for those libraries and a deep sampler and
scripting host for building instruments.

Choose it when a library requires it. For your own samples `nota-mosaic` (many zones) and
`nota-sampler` (one sample) stay inside the project and need no plug-in.

**Install:** commercial, from Native Instruments (native-instruments.com) only. It is not in
Nota's plug-in store.

## Signal flow

A rack holds instruments, each on its own MIDI channel. Instrument: groups of zones → group
filters, envelopes and effects → instrument insert and send effects → an output channel → the
plug-in's outputs.

## Parameters that matter

NI Kontakt 8 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Expression (CC 11) and dynamics (CC 1)** — on most orchestral libraries, dynamics
  crossfades layers and expression is volume.
- **Key switches** — low notes that choose the articulation. They are notes in the clip, so
  keep them out of transposition.
- **Instrument volume, pan and MIDI channel.**
- **Host automation slots** — a control inside a library appears to the host only after it is
  assigned to one.

## Recipes

- **String section:** one instance per section, long articulation, dynamics curve on each
  phrase, key switch 1/16 before a change to short notes.
- **Solo piano:** velocity range 25–110 for a soft part, room microphone up instead of an added
  reverb.
- **Double a synth pad:** a quiet string ensemble one octave above, high-passed at 250 Hz,
  `nota-chamber` shared by both.
- **Percussion hits:** several instruments on one channel for a layered hit, `nota-compressor`
  with a slow attack after them.

## Common mistakes

- **Expecting any knob in a library to be automatable:** assign it first, then read the
  parameter list again.
- **All instruments on one channel or in omni:** every part plays every note.
- **Memory:** purge unused samples, and freeze finished tracks.
- **Quantizing slow strings to the grid:** their attack takes time. Move notes 50–150 ms
  earlier.

## What to check

- `describe_device` → `identity.plugin` shows Kontakt 8; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Missing samples dialog: the library folder has moved or is not installed on this computer.
