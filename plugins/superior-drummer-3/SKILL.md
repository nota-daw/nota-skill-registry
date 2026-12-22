---
name: superior-drummer-3
description: How to use Toontrack Superior Drummer 3 in Nota - kits, microphones, bleed and outputs, with recipes for rock, metal, jazz and pop drums and for replacing recorded drums.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [drums, acoustic, rock, metal, plugin]
targets:
  plugin: { format: VST3, name: "Superior Drummer 3", vendorUrl: "https://www.toontrack.com/product/superior-drummer-3/" }
---

# Toontrack Superior Drummer 3

## What it is for

A large, multi-microphone acoustic drum library with a full mixer, effects, grooves and a
tracker that turns recorded drums into MIDI. It is made for drums that must pass as a produced
studio recording and be mixed like one.

Choose it when acoustic drums carry the song and need microphone-level control. EZdrummer 3 is
faster. For electronic kits use Nota Rhythm or a drum rack.

**Install:** commercial, from Toontrack (toontrack.com) only. It is not in Nota's plug-in
store.

## Signal flow

MIDI note → drum and articulation with velocity layers → close, overhead and room microphones,
with bleed between them → internal mixer with effects → stereo output or separate outputs.

## Parameters that matter

Toontrack Superior Drummer 3 has no adapter profile in Nota yet. Find each control below by
name in the list `describe_device` returns and address it by its stable id; exact names can
differ between versions. What the plug-in does not expose is set in its own editor.

- **Microphone levels** — close for impact, overheads for the kit image, rooms for size.
- **Velocity curve and humanize** per drum.
- **Envelope, pitch and level** per drum.
- **Bleed amount** — less for control, more for realism.
- **Macro controls** — group several moves for automation.

## Recipes

- **Modern rock:** rooms compressed hard and tucked 10 dB under, snare pitch slightly down,
  kick close mic up 2 dB, `nota-compressor` glue on the drum bus.
- **Metal:** bleed low, a sample layer on kick and snare, fast parts with velocity between 95
  and 120 and alternate hands, short rooms.
- **Jazz:** brushes or a small kit, overheads as the main sound, close mics low, no bus
  compression.
- **Pop verse to chorus:** automate the room level up 3–4 dB in the chorus.

## Common mistakes

- **Every hit at velocity 127:** the loudest layer repeats and sounds like a machine. Accents
  110–120, others 70–100, ghost notes 20–45.
- **Three hands:** a drummer cannot play ride, hi-hat and snare at once.
- **Extra reverb before using the rooms:** the space is already recorded.

## What to check

- `describe_device` → `identity.plugin` shows Superior Drummer 3; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The note map: hats and cymbals have many articulations, so check the hi-hat openness notes
  before writing a groove.
