---
name: ample-guitar-m-lite
description: How to use the free Ample Guitar M Lite in Nota - articulation key switches and the strummer, with recipes for folk strums, fingerpicking, pop layers and slides.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [guitar, acoustic, free, plugin, strumming]
targets:
  plugin: { format: VST3, name: "AGML2", vendorUrl: "https://www.amplesound.net/en/pro-pd.asp?id=7" }
---

# Ample Guitar M Lite

## What it is for

A free, reduced version of Ample Sound's sampled Martin-style steel-string acoustic guitar. It
has real articulations, a chord strummer and a tab player, and it sounds convincing in a pop,
folk or indie arrangement.

Choose it when an acoustic guitar part is needed and nobody can record one. Nota has no
built-in acoustic guitar; a multisample in `nota-mosaic` works without strumming.

**Install:** free, from Ample Sound (amplesound.net) with registration. It is not in Nota's
plug-in store.

## Signal flow

Notes and key switches → string and fret choice → articulation samples → legato, slides and
noises → simple effects and doubling → output. The strummer turns a held chord and pattern
notes into strokes.

## Parameters that matter

Ample Guitar M Lite has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Key switches in the low octave** — sustain, hammer-on and pull-off, slide, palm mute and
  others.
- **Strum mode notes** — down, up, muted strokes on set keys.
- **Capo position.**
- **Doubling** — two takes panned left and right.
- **Release and finger noise levels.**

## Recipes

- **Folk strum:** strum mode, down on beats and up on offbeats at lower velocity, one muted
  stroke per bar, capo to suit the key.
- **Fingerpicking:** sustain articulation, bass note on beats 1 and 3, upper strings between,
  notes overlapping, timing loosened by 5–15 ms.
- **Pop layer:** doubling on, high-pass at 200 Hz, `nota-compressor` 3:1, low under the synths.
- **Slide fill:** slide key switch just before the target note at the end of a phrase.

## Common mistakes

- **Piano voicings:** a guitar has six strings and wide gaps. Use guitar chord shapes.
- **Key switches moved by transposing the clip:** the articulation changes. Move only the
  played notes.
- **All strokes at one velocity:** up-strokes are lighter and catch fewer strings.

## What to check

- `describe_device` → `identity.plugin` shows AGML2; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
