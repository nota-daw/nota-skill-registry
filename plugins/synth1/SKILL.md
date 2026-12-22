---
name: synth1
description: How to use the free Synth1 in Nota - two oscillators, sync and FM, unison and a huge preset culture, with recipes for trance leads, basses, plucks and pads.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, analog, free, plugin, lead]
targets:
  plugin: { format: VST2, name: "Synth1 VST", vendorUrl: "https://daichilab.sakura.ne.jp/softsynth/index.html" }
---

# Synth1

## What it is for

A small, free virtual analog synthesizer by Ichiro Toda, modelled in spirit on a red
Scandinavian performance synth of the 1990s. It uses very little CPU and has thousands of user
presets, mostly for trance, techno and synth-pop.

Choose it to open an old project or a known preset bank. For new sounds Nota Volt has the same
structure and works on every platform.

**Install:** free of charge, from its author's site (daichilab.sakura.ne.jp). It is not in
Nota's plug-in store. It is a VST2 plug-in: Nota finds it only when the VST2 folder it is in is
on the scan list in Preferences.

## Signal flow

Oscillator 1 and oscillator 2 (with sync, ring modulation and FM from 2 to 1) plus a sub
oscillator → mixer → filter with drive → amplifier → effect (distortion and similar),
equalizer, delay, chorus or flanger → output. Two LFOs, a modulation envelope, an arpeggiator
and unison.

## Parameters that matter

Synth1 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Oscillator mix, detune and FM amount.**
- **Filter type, frequency, resonance and envelope amount.**
- **Play mode (poly, mono, legato), portamento and unison voices.**
- **Delay and chorus levels.**

## Recipes

- **Trance lead:** two saws detuned slightly, unison 4–6, low-pass three quarters open, delay
  at 3/16, chorus on.
- **Sync lead:** sync on, the modulation envelope sweeping oscillator 2 pitch, mono with
  portamento.
- **Techno stab:** saw plus square a fifth apart, short filter envelope, resonance medium,
  `nota-reverb` after it.
- **Round bass:** square with the sub oscillator, low-pass, mono, chorus off.

## Common mistakes

- **Installing a 32-bit build:** Nota needs the 64-bit one.
- **Delay and chorus left on in bass presets:** turn them off and keep the low end mono.
- **Expecting it on Apple silicon:** old builds may not load; use Nota Volt there.

## What to check

- `describe_device` → `identity.plugin` shows Synth1 VST; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
