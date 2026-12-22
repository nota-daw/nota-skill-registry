---
name: d16-punchbox
description: How to use D16 PunchBOX in Nota - building kicks from click, tops, tonal and sub layers, with recipes for techno, house, hardstyle-type and 808-style kicks.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [kick, drums, techno, plugin, synth]
targets:
  plugin: { format: VST3, name: "PunchBOX", vendorUrl: "https://d16.pl/punchbox" }
---

# D16 PunchBOX

## What it is for

A bass drum synthesizer: sample layers for click, tops and tonal parts, a sine generator with a
pitch envelope for the body, or models of classic drum machine kicks, followed by a small
effects chain. It makes a finished, tuned kick in one place.

Choose it when the kick is the centre of the track. Nota Rhythm has analog and FM kick voices,
and a layered pad in a drum rack does the rest.

**Install:** commercial, from D16 Group (d16.pl) only. PunchBox 2 is the current version; the
ideas here apply to both, and this skill targets the first one's name. It is not in Nota's
plug-in store.

## Signal flow

Four generators: click, tops, tonal samples and the kick or sub generator, each with tuning,
envelope and filter → mixer → effects (such as distortion, bit crusher, equalizer, filter,
limiter) in a free order → output.

## Parameters that matter

D16 PunchBOX has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Kick generator pitch, pitch envelope amount and decay** — punch and note.
- **Amplitude decay** — length against the bass line.
- **Click and tops level** — how it is heard on small speakers.
- **Distortion amount and limiter.**

## Recipes

- **House kick:** body at F or G (about 43–49 Hz), decay 250 ms, soft click, very little
  distortion.
- **Techno rumble source:** short kick here, a copy to `nota-reverb`, low-passed at 120 Hz and
  ducked by `nota-shutter`.
- **Hard kick:** distortion before the filter, body pitch falling from high to about 50 Hz,
  limiter 3–4 dB.
- **Long 808-style:** sine body, decay 900 ms, tuned per song, tops off, light saturation for
  harmonics.

## Common mistakes

- **An untuned kick:** set the body to the root or fifth of the song.
- **Two sub layers in phase conflict:** keep one source below 100 Hz.
- **Kick longer than the space before the bass:** shorten the decay first and compress later.

## What to check

- `describe_device` → `identity.plugin` shows PunchBOX; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Peak level with the kick alone: about −8 to −6 dBFS leaves room for the rest.
