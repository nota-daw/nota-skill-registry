---
name: cytomic-the-glue
description: How to use Cytomic The Glue in Nota - a circuit-modelled console bus compressor with range and clipper, with recipes for mix glue, drums, parallel smash and ducking.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, bus, glue, mixing, plugin]
targets:
  plugin: { format: VST3, name: "The Glue", vendorUrl: "https://cytomic.com/product/glue/" }
---

# Cytomic The Glue

## What it is for

A detailed circuit model of the console bus compressor, with additions the hardware lacks:
range, dry/wet mix, side-chain filter, external side-chain, a soft peak clipper and
oversampling.

Choose it for accurate behaviour of that circuit. `nota-compressor` with the glue character,
range and mix gives a near result in Nota.

**Install:** commercial, from Cytomic (cytomic.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → side-chain with high-pass (internal or external key) → VCA model → make-up → peak
clipper → dry/wet → output.

## Parameters that matter

Cytomic The Glue has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Threshold, ratio (2, 4, 10), make-up.**
- **Attack** — 0.01 to 30 ms; **release** — 0.1 to 1.2 s and auto.
- **Range** — a limit on the maximum reduction.
- **Side-chain high-pass and external key.**
- **Peak clip in and dry/wet.**

## Recipes

- **Mix bus:** 2:1, attack 10–30 ms, auto release, range −4 dB, side-chain high-pass 80 Hz, 1–2
  dB.
- **Drum bus:** 4:1, attack 3 ms, release 0.1–0.2 s, 4 dB, clip in on.
- **Parallel smash:** 10:1, fastest attack and release, mix 25 %.
- **Gentle pump:** external key from the kick, 4:1, release 0.2 s, range −6 dB.

## Common mistakes

- **The clipper left in without noticing:** peaks distort; check with it out.
- **High oversampling while composing:** keep it for the render.
- **Range at zero:** no compression at all, whatever the threshold.

## What to check

- `describe_device` → `identity.plugin` shows The Glue; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
