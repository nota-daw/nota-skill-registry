---
name: serum-2
description: How to drive Xfer Serum 2 from Nota - its wavetable signal flow, the controls Nota's adapter names, macros, and recipes for basses, leads, plucks and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, plugin, bass, lead]
targets:
  plugin: { format: VST3, name: "Serum 2", uid: "c441d38e", versions: ">=2.1.5" }
---

# Serum 2

## What it is for

Xfer Records' wavetable synthesizer: three wavetable/sample/granular oscillators (A, B, C), a
sub oscillator, a noise oscillator, two filters, envelopes, LFOs, a modulation matrix and a
large effects rack. It is a standard for modern bass, lead and pluck sounds in EDM, pop and
hip-hop.

Choose it over a Nota built-in when a sound needs wavetable morphing (moving through a table
with `control: A WT Pos`), Serum's growl and Reese basses, or presets made for it. For classic
subtractive sounds, Nota Volt does the same job with no plug-in.

**Install:** commercial, from Xfer Records (xferrecords.com) only. It is not in Nota's
plug-in store.

## Signal flow

Oscillators A, B, C, Sub and Noise → Filter 1 and Filter 2 (serial or parallel routing per
oscillator) → effects rack → output. Envelope 1 is hard-wired to the amplitude; Envelopes 2–4
and the LFOs modulate anything through the matrix. Macros 1–8 are the performance controls
presets map to their most important moves.

## Parameters that matter

Nota's adapter profile names these controls for `set_device_params` (`raw` entries by `id`
= control name, values normalised 0..1) and groups them by category:

| Group | Controls |
|---|---|
| oscillators | `control: A Enable`, `control: A Level`, `control: A WT Pos`, `control: B Enable`, `control: B Level`, `control: B WT Pos`, `control: C Enable`, `control: C Level`, `control: C WT Pos`, `control: Sub Enable`, `control: Sub Level`, `control: Sub Shape` |
| filters | `control: Filter 1 Freq`, `control: Filter 2 Freq` |
| envelopes | `control: Env 1 Attack`, `control: Env 1 Decay`, `control: Env 1 Sustain`, `control: Env 1 Release` |
| lfos | `control: LFO 1 Rate` |
| global | `control: Porta Time`, `control: Mono Toggle`, `control: Legato` |
| macros | `control: Macro 1` … `control: Macro 8` |

Everything else (filter type, resonance, effects, the matrix) is reachable through the
plug-in's own parameter list from `describe_device` (by its stable id), or in its editor.

- **Wavetable position** (`control: A WT Pos`) is the main tone control: automating or
  modulating it is what makes a Serum sound move.
- **Macros** are the safest controls to automate on a preset: the preset designer mapped them.
- **Filter 1 Freq** is the brightness of most presets.

## Recipes

- **Reese bass:** A and B on a saw-like table, B detuned and both in unison inside Serum;
  `control: Mono Toggle` on, `control: Legato` on, `control: Porta Time` around 0.1; Filter 1
  low-pass, `control: Filter 1 Freq` 0.35–0.5, slow LFO 1 on the filter
  (`control: LFO 1 Rate` low). In Nota, follow it with `nota-forge` for drive and
  `nota-utility` with `nota-utility.Mono Below` on.
- **Sub layer:** `control: Sub Enable` on, `control: Sub Shape` sine, `control: Sub Level`
  0.5–0.7 under a mid-range bass.
- **Pluck:** `control: Env 1 Attack` 0, `control: Env 1 Decay` 0.2–0.3,
  `control: Env 1 Sustain` 0, `control: Env 1 Release` 0.2; filter envelope inside Serum.
- **Evolving pad:** slow attack and release (`control: Env 1 Attack` 0.5+,
  `control: Env 1 Release` 0.6+), automate `control: A WT Pos` over 8–16 bars, add
  `nota-chamber` or `nota-reverb` after it.
- **Performance:** automate `control: Macro 1`–`control: Macro 4` instead of deep
  parameters on a preset.

## Common mistakes

- **Writing raw indices instead of names:** indices change between versions; use the
  adapter's control names or the stable ids.
- **Too many unison voices on a bass:** a wide, phasey low end. Keep the sub mono.
- **Leaving Serum's own limiter or master effects on** and then mixing into them.
- **Ignoring the version check:** the adapter applies to Serum 2 ≥ 2.1.5; on other versions
  `describe_device` says the identity check failed and the controls are unnamed.

## What to check

- `describe_device` → `identity.plugin` shows Serum 2 and the parameters carry adapter
  groups; `notes` is empty.
- `get_device_state` after an edit: the values you set read back.
