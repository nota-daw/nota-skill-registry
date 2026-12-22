---
name: spire
description: How to use Reveal Sound Spire in Nota - oscillator modes, dual filters and the built-in shaper, with recipes for EDM leads, psytrance basses and plucks.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, edm, plugin, lead, bass]
targets:
  plugin: { format: VST3, name: "Spire", vendorUrl: "https://www.reveal-sound.com/" }
---

# Reveal Sound Spire

## What it is for

A polyphonic synthesizer aimed at electronic dance music: four oscillators with modes from
classic waves to FM, hard sync-like and vowel shapes, each with its own unison, followed by two
multimode filters and a mastering-style effects section. It sounds bright and finished straight
away.

Choose it for loud, polished EDM, trance and psytrance sounds. For a single bass or lead voice
with room to process it, use Nota Volt followed by `nota-forge`.

**Install:** commercial, from Reveal Sound (reveal-sound.com) only. It is not in Nota's plug-in
store.

## Signal flow

Oscillators 1–4 → filter 1 and filter 2 (each oscillator sets its balance between them; serial
or parallel) → shaper, phaser and chorus, delay, reverb → EQ and compressor (X-Comp) → output.
Four envelopes, four LFOs and two steppers modulate through the matrix.

## Parameters that matter

Reveal Sound Spire has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Oscillator mode, CtrlA and CtrlB** — the two controls change meaning with the mode; they
  are the main timbre controls.
- **Unison voices, detune and density** per oscillator.
- **Filter 1 and 2 cutoff, and the filter balance.**
- **Macros** — performance controls in presets, and the best automation targets.

## Recipes

- **Festival lead:** two saw oscillators with 7–9 unison voices, a third an octave up, light
  shaper drive, X-Comp low; cut below 200 Hz with `nota-eq-8`.
- **Psytrance bass:** one saw, unison 1, fixed start phase, low-pass with a fast envelope decay
  (80–150 ms), no reverb; play 1/16 notes between the kicks.
- **Vowel lead:** a vowel-mode oscillator with an LFO at 1/4 on CtrlA, mono with glide.
- **Pluck chord:** short filter envelope, small amount of delay, velocity to cutoff.

## Common mistakes

- **Keeping X-Comp and the EQ boosted from the preset:** the sound arrives already limited, and
  the mix has no headroom. Lower the output first.
- **Free-running phase on a bass:** set the phase so each note starts alike.
- **Automating CtrlA after changing the mode:** the same control now does something else.

## What to check

- `describe_device` → `identity.plugin` shows Spire; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
