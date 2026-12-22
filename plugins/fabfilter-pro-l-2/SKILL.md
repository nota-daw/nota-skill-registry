---
name: fabfilter-pro-l-2
description: How to use FabFilter Pro-L 2 in Nota - limiting styles, lookahead, true peak and loudness metering, with recipes for streaming masters, loud EDM, buses and peaks.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [limiter, mastering, loudness, true-peak, plugin]
targets:
  plugin: { format: VST3, name: "FabFilter Pro-L 2", vendorUrl: "https://www.fabfilter.com/products/pro-l-2-limiter-plug-in" }
---

# FabFilter Pro-L 2

## What it is for

A transparent true-peak limiter with eight styles, adjustable lookahead, attack and release,
surround support and full loudness metering. It is a common last plug-in on a master.

Choose it when a certain style suits the material better. `nota-ceiling` also limits true peaks
and reports integrated loudness as values an agent can read, so try it first.

**Install:** commercial, from FabFilter (fabfilter.com) only. It is not in Nota's plug-in
store.

## Signal flow

Input gain → fast transient stage with lookahead → slower release stage → output level
(ceiling) → optional dither. Oversampling and true-peak limiting surround it.

## Parameters that matter

FabFilter Pro-L 2 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Gain** — how hard the limiter is pushed.
- **Output level** — the ceiling.
- **Style** — transparent, punchy, dynamic, aggressive, modern, allround, bus and safe.
- **Lookahead, attack and release.**
- **Channel linking for transients and release.**
- **True peak limiting and oversampling.**

## Recipes

- **Streaming master:** modern style, ceiling −1 dB, true peak on, gain until −12 to −9 LUFS
  with at most 3 dB of reduction.
- **Loud EDM:** aggressive, lookahead about 1 ms, fast release, a clipper before it for 2 dB.
- **Acoustic:** transparent, 1–2 dB on the loudest peaks only.
- **Drum bus:** bus style, 2–3 dB, attack short.

## Common mistakes

- **Limiting 6 dB and more for loudness:** clip and compress in small steps earlier.
- **Lookahead at 0 on bass-heavy music:** distortion.
- **Unity gain listening ignored:** turn it on to hear what limiting costs.

## What to check

- `describe_device` → `identity.plugin` shows FabFilter Pro-L 2; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Integrated loudness and true peak over the whole song, for example with `nota-ceiling` set
  only to measure.
