---
name: korg-m1
description: How to use the KORG M1 software in Nota - the house piano and organ, combinations and effects, with recipes for 90s house, new age pads and pop layers.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [keys, rompler, house, plugin, piano]
targets:
  plugin: { format: VST3, name: "M1", vendorUrl: "https://www.korg.com/us/products/software/kc_m1/" }
---

# KORG M1

## What it is for

A recreation of KORG's 1988 workstation with its original sample set and later expansion cards.
Two of its programs, the bright piano and the short organ bass, define 1990s house; its pads
and choirs define the new-age and pop ballads of the period.

Choose it when the reference is the M1 itself. For a generic house organ or piano, use Nota
Operator or a multisample in `nota-mosaic`.

**Install:** commercial, from KORG (korg.com) only. It is not in Nota's plug-in store.

## Signal flow

A program holds one or two oscillators, each a multisample → low-pass filter without resonance
→ amplifier. A combination layers or splits up to eight programs. Two effect processors follow,
in series or parallel → output.

## Parameters that matter

KORG M1 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Program or combination choice** — most of the work.
- **Filter cutoff and envelope intensity.**
- **Amplifier attack and release.**
- **Oscillator balance and detune** in double programs.
- **Effect 1 and 2 balance** — original programs are quite wet.

## Recipes

- **House piano:** the bright 16-foot-style piano program, chords in inversion around C4 on the
  offbeats, effects halved, `nota-compressor` with a quick release.
- **Organ bass:** the second organ program played C1–C3 with short notes, `nota-eq-8` high
  shelf a little down.
- **Universe-style pad:** a choir and pad program under the chorus at low level, high-passed at
  200 Hz.
- **Slap or lead line:** a single-oscillator program, effects off, `nota-delay` 1/8.

## Common mistakes

- **Factory reverb plus the mix's reverb:** lower the program's effect balance.
- **Adding a modern resonant sweep in the plug-in:** the original filter has no resonance; use
  `nota-auto-filter` after it.
- **Voicing the piano with thick left-hand chords:** the classic part is mid-range and sparse.

## What to check

- `describe_device` → `identity.plugin` shows M1; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
