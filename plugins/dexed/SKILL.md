---
name: dexed
description: How to use Dexed, the free DX7-style FM synth, in Nota - loading SysEx banks and editing operators, with recipes for electric pianos, basses, bells and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [fm, synth, free, open-source, keys]
targets:
  plugin: { format: VST3, name: "Dexed", vendorUrl: "https://asb2m10.github.io/dexed/" }
---

# Dexed

## What it is for

A free, open-source (GPL-3.0) FM synthesizer closely modelled on the Yamaha DX7: six operators,
32 algorithms and support for the original's SysEx patch banks. It gives authentic 1980s
electric pianos, basses, bells and brass.

Choose it for real DX7 patches or six-operator sounds. Nota Operator has four operators and a
filter and is quicker to program from scratch; `nota-keys` is the choice for a struck, not FM,
electric piano.

**Install:** from Nota's plug-in store (id `dexed`). It loads DX7 SysEx banks (.syx), which are
a separate download.

## Signal flow

Six operators, each a sine with its own envelope, level and frequency ratio, connected by the
chosen algorithm: carriers are heard, modulators change the carriers' tone; one operator has
feedback → a simple added low-pass filter → output. One LFO and a pitch envelope serve all
operators.

## Parameters that matter

Dexed has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Algorithm** — which operators are carriers and which modulate.
- **Operator output level** — on a carrier it is loudness, on a modulator it is brightness.
- **Operator coarse and fine frequency** — whole-number ratios are harmonic, others bell-like.
- **Operator envelope rates and levels, and velocity sensitivity.**
- **Feedback, cutoff and resonance.**

## Recipes

- **Electric piano:** algorithm 5, carriers at ratio 1, one modulator at ratio 14 with a short
  decay and velocity for the tine, the others at 1; `nota-chorus` after it.
- **Solid bass:** algorithm 16 or similar with one carrier, modulators at 1 and 0.5, fast decay
  on the modulators, mono.
- **Bell:** modulator ratios such as 3.5 or 1.41, long release, low modulator level.
- **Slow glass pad:** attack over 1 s on carriers and longer on modulators, `nota-chamber` on a
  send.

## Common mistakes

- **Raising modulators to get volume:** that makes it brighter and harsher. Raise carriers.
- **No velocity on modulators:** FM comes alive when harder notes are brighter.
- **Chords low in the register:** FM gets dense there; keep the bass to single notes.

## What to check

- `describe_device` → `identity.plugin` shows Dexed; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
