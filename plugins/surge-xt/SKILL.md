---
name: surge-xt
description: How to use Surge XT, the free open-source hybrid synth, in Nota - installing it from Nota's store, its two-scene signal flow, and recipes for basses, leads, pads and FM.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, fm, free, open-source]
targets:
  plugin: { format: VST3, name: "Surge XT" }
---

# Surge XT

## What it is for

A free, open-source (GPL-3.0) hybrid synthesizer by the Surge Synth Team: two scenes (A and
B), each with three oscillators of many types — classic, modern, wavetable, window, sine, FM2,
FM3, string, twist (Plaits-style), alias and audio input — two filters with many models,
waveshapers, twelve LFOs per scene, and a large effects section. `Surge XT Effects` is its
effects-only twin.

Choose it when a project must stay free and portable, for FM and physical-modelling colours,
or when two layered or split sounds should live in one instrument (the scenes).

**Install:** from Nota's plug-in store (id `surge-xt`). The store ships the plug-ins only;
factory patches and wavetables are a separate download from the Surge website.

## Signal flow

Per scene: oscillators 1–3 (plus noise and ring modulation) → mixer → filter 1 and filter 2
in one of the filter configurations (serial, parallel, dual, stereo, ring, wide) with a
waveshaper between them → scene output. The scene mode chooses single, split (by key),
dual (layered) or channel split. Both scenes go to the effects (inserts per scene, sends,
global) → output.

## Parameters that matter

Surge XT has no adapter profile in Nota yet, so its controls are addressed by the stable ids
`describe_device` lists (use `group` to page through them). The ones that matter most:

- **Scene mode, active scene** — which scenes play and how.
- **Osc 1–3 type and pitch; osc mixer levels** — the source.
- **Filter 1 cutoff and resonance; filter configuration; waveshaper drive** — the tone.
- **Filter EG and amp EG** (attack, decay, sustain, release) — the shape.
- **Macros 1–8** — the performance controls of a patch; the safest to automate.
- **Polyphony and play mode** (poly, mono, mono legato, mono with portamento).

## Recipes

- **Saw lead:** one classic osc with unison 3–5 voices, filter 1 low-pass 24 dB, cutoff
  around 60 %, small filter-EG amount; add `nota-delay` and `nota-reverb` after it.
- **FM bell / electric piano:** FM2 osc with ratio 1:2 or 1:3.5, short decay on the
  modulation, amp EG with a long release.
- **Bass:** mono legato with portamento, one classic osc (saw or square) plus a second an octave lower, low-pass
  filter with drive into the waveshaper; follow with `nota-forge` for grit.
- **Layered pad:** scene mode dual: scene A a slow wavetable pad, scene B a filtered noise
  or string layer; long amp EG release; `nota-chamber` after it.
- **Split keyboard:** scene mode split at C3: bass in scene A, lead in scene B.

## Common mistakes

- **Expecting factory patches after a store install:** download them from the Surge site.
- **Both scenes playing by accident** (dual mode): the patch sounds doubled.
- **Indices instead of stable ids:** indices can move between versions.

## What to check

- `describe_device` → `identity.plugin` shows Surge XT; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
