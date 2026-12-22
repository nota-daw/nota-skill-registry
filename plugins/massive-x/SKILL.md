---
name: massive-x
description: How to use Native Instruments Massive X in Nota - wavetable modes, the routing page and Performers, with recipes for basses, evolving pads, plucks and rhythmic parts.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, plugin, bass, lead]
targets:
  plugin: { format: VST3, name: "Massive X", vendorUrl: "https://www.native-instruments.com/en/products/komplete/synths/massive-x/" }
---

# NI Massive X

## What it is for

A wavetable synthesizer with two main oscillators, each with many reading modes, two
phase-modulation oscillators, free routing and three Performers: drawn modulation patterns of
up to eight bars. It suits modern bass, techno and cinematic rhythmic sounds.

Choose it for drawn rhythmic modulation and aggressive wavetable modes. For a straightforward
wavetable sound use Nota Aurora.

**Install:** commercial, from Native Instruments. Massive XL replaced it in October 2026 and
Massive X is no longer sold on its own, so this skill is for people who already have it; its
presets load in Massive XL. It is not in Nota's plug-in store.

## Signal flow

Wavetable oscillators 1 and 2 (phase-modulated by the PM oscillators) and noise → filter,
insert effects A, B and C, in an order you patch on the routing page → amplifier → stereo
effects X, Y and Z → output. Envelopes, LFOs, Performers and trackers modulate by drag and
drop.

## Parameters that matter

NI Massive X has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Macros 1–16** — the automation controls, visible in every preset.
- **Wavetable position and the mode's own controls.**
- **PM amount** — from a slight edge to noise.
- **Filter cutoff; amp envelope attack and release.**
- **Unison voices, spread and width.**

## Recipes

- **Hard bass:** one oscillator in a bend or hardsync mode, PM low, filter low-pass, an insert
  distortion before the filter; a sine sub from the second oscillator routed past the filter.
- **Two-bar rhythm pad:** hold a chord and draw a Performer pattern on the amplifier and
  cutoff.
- **Pluck:** short envelope on wavetable position and level together, light unison.
- **Techno drone:** noise and wavetable into a resonant filter, slow LFO on PM amount, macro on
  everything.

## Common mistakes

- **Unpatched modules:** a filter that seems dead is usually not connected on the routing page.
- **Confusing it with the older Massive:** presets do not transfer.
- **Performers started by note, not by transport:** check their retrigger setting when a rhythm
  drifts against the drums.

## What to check

- `describe_device` → `identity.plugin` shows Massive X; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
