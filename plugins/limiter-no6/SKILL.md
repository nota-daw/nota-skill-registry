---
name: limiter-no6
description: How to use the free Limiter No6 in Nota - five small stages from RMS compressor to true peak, with recipes for masters, drum buses and loud mixes and gain staging.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [limiter, clipper, mastering, free, plugin]
targets:
  plugin: { format: VST2, name: "LimiterNo6", vendorUrl: "https://www.tokyodawn.net/vladg-limiter-n6/" }
---

# Limiter №6

## What it is for

A free mastering chain by Vladislav Goncharov: RMS compressor, peak limiter, high-frequency
limiter, clipper and true-peak limiter. Its idea is to share gain reduction among several
stages so that none works hard.

Choose it to keep an old project working or to learn staged limiting. In Nota,
`nota-compressor`, `nota-forge` and `nota-ceiling` in a row do the same in current software.

**Install:** free, now a legacy download from Tokyo Dawn Labs (tokyodawn.net) without support;
it may not run on current systems. It is not in Nota's plug-in store. It is a VST2 plug-in:
Nota finds it only when the VST2 folder it is in is on the scan list in Preferences.

## Signal flow

Input → RMS compressor → peak limiter → HF limiter → clipper → true-peak limiter → output. Each
module can be bypassed.

## Parameters that matter

Limiter №6 has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Compressor threshold, ratio and gain.**
- **Peak limiter threshold, speed and gain; multiband or wideband mode.**
- **HF limiter threshold.**
- **Clipper level and softness.**
- **Protection (true peak) ceiling; oversampling.**

## Recipes

- **Master:** compressor 1 dB, peak limiter 1–2 dB, clipper 1 dB, protection −1 dB.
- **Drum bus:** compressor and clipper only, 2 dB each.
- **Bright EDM mix:** HF limiter 1–2 dB so the hats do not dominate.
- **Loud demo:** 1.5 dB in every stage instead of 6 dB in the last one.

## Common mistakes

- **All modules at preset values:** set them from left to right, watching each meter.
- **Looking for a VST3 build:** the published one is VST2.
- **True-peak stage doing the main work:** it is a safety net.

## What to check

- `describe_device` → `identity.plugin` shows LimiterNo6; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
