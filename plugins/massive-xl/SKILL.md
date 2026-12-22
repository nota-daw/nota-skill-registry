---
name: massive-xl
description: How to use Native Instruments Massive XL in Nota - wavetable modes, open routing, Performers, Morpher and macros, with recipes for basses, leads, pads and patches from a sample.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, mpe, plugin, bass]
targets:
  plugin: { format: VST3, name: "Massive XL", vendorUrl: "https://www.native-instruments.com/products/massive-xl" }
---

# NI Massive XL

## What it is for

The October 2026 successor to Massive X: two wavetable oscillators with ten modes and imported
tables, open routing, drawn Performers, and new effects such as Raum, Replika Shimmer and Tape
Wobble. It adds quick ways to a patch: Mutator, Randomizer, Morpher, Animator and a Preset
Generator that turns an audio file into editable patches. Massive X presets and Expansions load
in it.

Choose it for aggressive or moving wavetable sounds and for existing Massive X content. For one
clean wavetable and a filter, Nota Aurora is lighter; for a plain analog bass, Nota Volt.

**Install:** commercial, from Native Instruments (native-instruments.com) only. A free Massive
XL Player plays presets with the Morpher and Animator but has no Mutator or Preset Generator.
It needs a processor with AVX, or Apple silicon. It is not in Nota's plug-in store.

## Signal flow

Wavetable oscillators 1 and 2 with phase modulation, plus noise → filter and insert effects in
any order you patch on the routing page, with feedback → amplifier → stereo effects → output.
Envelopes, LFOs, Performers and Trackers modulate by drag and drop. MPE and polyphonic
aftertouch are sources from version 2.1.

## Parameters that matter

NI Massive XL has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Macros** — what presets expose, and the safest automation targets.
- **Morpher position and Animator amount** — one gesture for the whole sound.
- **Wavetable position and the controls of the chosen oscillator mode.**
- **Phase modulation amount** — from a light edge to noise.
- **Filter cutoff and resonance; amplifier attack and release.**
- **Unison and glide; effect mix.**

## Recipes

- **Heavy bass:** one oscillator in a bend or sync-type mode with little phase modulation, an
  insert distortion before a low-pass filter, a sine from oscillator 2 patched past the filter,
  mono.
- **Rhythmic part from a chord:** hold one chord for two bars, draw a Performer on level and
  cutoff, macro on its depth.
- **Patch from a sample:** the user drops a short, single-sound file on the Preset Generator
  with the slider near Match, picks one of the four results, then trims effects and sets
  macros.
- **Moving pad:** slow LFO on wavetable position, attack 1 s, release 3 s, automate the Morpher
  across 16 bars, the internal reverb low and `nota-chamber` on a send.
- **Bright lead:** a glassy table, unison 4, short glide, `nota-delay` 1/8 dotted, high-pass at
  150 Hz with `nota-eq-8`.

## Common mistakes

- **Asking an agent to run the Preset Generator, Mutator or Randomizer:** they are used in the
  plug-in's window, by the user. The agent can adjust macros and exposed controls afterwards.
- **A module that does nothing:** it is probably not connected on the routing page.
- **Preset effects left at full:** Raum and Shimmer fill the mix. Lower them before adding
  Nota's sends.
- **Loading presets of the original Massive:** compatibility covers Massive X content only.
- **Swapping it for Massive X in an old project:** it is a separate plug-in, so the old track
  still looks for Massive X. Save the preset there, load it here, then redo the automation.
- **Using a recognizable recording in the Preset Generator:** check the rights to the source
  first.

## What to check

- `describe_device` → `identity.plugin` shows Massive XL; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
