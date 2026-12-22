---
name: xln-xo
description: How to use XLN XO in Nota - exploring one-shots by similarity, building kits and beats, with recipes for hip-hop, house and trap kits and for exporting to Nota.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [drums, sample-browser, beat, plugin, hip-hop]
targets:
  plugin: { format: VST3, name: "XO", vendorUrl: "https://www.xlnaudio.com/products/xo" }
---

# XLN XO

## What it is for

A drum sample organizer and beat maker. It scans your one-shots, sorts them by type and draws
them on a map where similar sounds are neighbours, so you can swap a kick for one that is
close. An eight-channel sequencer plays the kit.

Choose it when you own thousands of samples and cannot find the right one. Once the kit is
chosen, a Nota Drum Rack keeps it inside the project.

**Install:** commercial, from XLN Audio (xlnaudio.com) only. It is not in Nota's plug-in store.

## Signal flow

Sample folders → similarity map → eight channels with level, pan, tone, pitch, envelope, delay
and reverb sends → master effects → output, stereo or separate. The sequencer has accents,
swing, groove and nudge; notes from Nota can trigger the channels instead.

## Parameters that matter

XLN XO has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Channel level, pan, pitch, decay and tone.**
- **Swing, groove amount and accentuator.**
- **Delay and reverb sends.**
- **Playback mode** — internal beat or incoming MIDI.

## Recipes

- **Boom-bap kit:** a dusty kick and snare, hats slightly late, swing 56–60 %, export the beat
  as MIDI and the samples to a drum rack.
- **House kit:** round kick, clap and two hats; keep the clap's neighbours as alternates for
  the second half.
- **Trap kit:** a short kick, long tuned bass hit on its own Nota track, hat rolls written in
  Nota, not in XO.
- **Fast variation:** lock the snare and use the similar-sample steps on the others.

## Common mistakes

- **XO's sequencer and a MIDI clip together:** two beats at once.
- **Leaving the kit in XO when sending the project to someone:** the samples are not in the
  project. Export or render.
- **Tuning the low kick last:** check its pitch against the bass first.

## What to check

- `describe_device` → `identity.plugin` shows XO; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
