---
name: melodyne-5
description: How to use Celemony Melodyne 5 in Nota - transferring audio, editing pitch, timing and level by note, with recipes for vocals, doubles, bass and samples and its limits.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [pitch-correction, vocal, editing, timing, plugin]
targets:
  plugin: { format: VST3, name: "Melodyne", vendorUrl: "https://www.celemony.com/en/melodyne/what-is-melodyne" }
---

# Celemony Melodyne 5

## What it is for

A note-based audio editor. It turns a recording into blobs that can be moved in pitch, time,
length, level and formant; higher editions edit chords and several tracks. It gives the most
natural vocal tuning when edited by hand.

Choose it for careful work on an exposed vocal. For automatic correction use `nota-auto-shift`,
and for timing use the warp markers of a Nota audio clip.

**Install:** commercial, from Celemony (celemony.com) only. It is not in Nota's plug-in store.

## Signal flow

Audio is transferred (played into the plug-in and stored) → analysed to notes → edited → played
back in place of the live input, in sync with the song.

## Parameters that matter

Celemony Melodyne 5 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Pitch centre, pitch modulation and pitch drift** — per note, in the window.
- **Note timing, length and separations.**
- **Sibilant balance, level and fades.**
- **Bypass and output level** — nearly all that the host can automate.

## Recipes

- **Lead vocal:** correct pitch centre 60–80 %, drift only on bad notes, leave slides.
- **Tight doubles:** align their timing to the lead, sibilants lower.
- **Bass guitar:** set all notes to the grid by 70 %, even levels.
- **Sample in another key:** polyphonic edition, move the third of the chord.

## Common mistakes

- **Moving the clip after the transfer:** the plug-in still plays the old audio at the old
  place. Finish arranging first, then transfer.
- **100 % on everything:** the singer disappears.
- **Expecting an agent to edit notes:** they are not parameters. The user edits in the window.
- **Effects before it:** transfer the dry recording.

## What to check

- `describe_device` → `identity.plugin` shows Melodyne; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- After editing, render the track to audio so that the project does not depend on the plug-in.
