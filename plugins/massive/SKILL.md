---
name: massive
description: How to use the original Native Instruments Massive in Nota - wave scanning, Performer and Stepper, macros and feedback, with recipes for wobbles, Reese basses, leads and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, dubstep, plugin, bass]
targets:
  plugin: { format: VST3, name: "Massive", vendorUrl: "https://www.native-instruments.com/products/massive" }
---

# NI Massive

## What it is for

The 2006 wavetable synthesizer that shaped dubstep, electro house and drum and bass. Three
wave-scanning oscillators, two filters, a feedback path and drawn rhythmic modulation give
heavy basses and sharp leads from a compact, clear layout.

Choose it for an old project, for its large pool of existing presets, or for that particular
bass sound. For a new wavetable sound Nota Aurora needs no plug-in. Massive XL (`massive-xl`)
is a different instrument and does not replace it in old projects.

**Install:** commercial, from Native Instruments (native-instruments.com) only. It is not in
Nota's plug-in store.

## Signal flow

Oscillators 1–3 (with a modulation oscillator for ring, phase or position modulation), noise
and feedback, each with a balance between the filters → filter 1 and filter 2 (serial to
parallel) → filter mix → amplifier → master effects FX1 and FX2 → EQ → output. Two insert
effects go at chosen points of the path, and any one oscillator can bypass the filters.

## Parameters that matter

NI Massive has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Macros 1–8** — the first eight parameters the plug-in gives to a host, and what presets are
  built around. Automate these.
- **Oscillator Wt-position and Intensity** — where in the table, and how strongly the wave is
  bent.
- **Filter 1 and 2 cutoff and resonance, and the serial/parallel and mix faders.**
- **Modulation oscillator phase and its target** — FM-like edge.
- **Voicing: voices, unison, monophon mode, pitch cutoff and pan spread.**
- **Oscillator restart (phase)** — a fixed start for tight basses.

## Recipes

- **Wobble bass:** two oscillators on a gritty table, a low-pass on filter 1, LFO synced to
  1/4, 1/8 and 1/8 triplet on cutoff and Wt-position; put the LFO rate on a macro and automate
  it per beat.
- **Reese:** two saw-type oscillators detuned 10–20 cents, slow movement on the filter, a sine
  oscillator sent through the bypass for the sub.
- **Electro lead:** unison 4 with pitch spread, a Performer pattern on cutoff, a hard-clip
  insert, `nota-delay` 1/8 after it.
- **Evolving pad:** slow envelope loop on Wt-position, low resonance, the dimension or chorus
  effect, `nota-chamber` on a send.

## Common mistakes

- **Unison on the sub:** keep the low sine in one voice, or cut the patch below 100 Hz and use
  a separate sub track.
- **Free-running phase on a bass:** each note hits differently. Turn on restart via gate.
- **Feedback raised without watching the level:** it grows suddenly. Put `nota-ceiling` after
  it while designing.
- **Mixing up Performers and Steppers with Nota's grid:** set their sync and restart so that
  the pattern begins on the bar.
- **Loading Massive X or Massive XL presets here:** the formats differ.

## What to check

- `describe_device` → `identity.plugin` shows Massive; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- An old project that asks for a missing Massive usually used the VST2 version; the current
  VST3 one is a separate entry in the plug-in list.
