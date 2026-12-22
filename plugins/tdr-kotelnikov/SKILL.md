---
name: tdr-kotelnikov
description: How to use the free TDR Kotelnikov in Nota - transparent wideband compression for masters and buses, with recipes for mastering, mix bus, vocals and classical dynamics.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, mastering, free, transparent, plugin]
targets:
  plugin: { format: VST3, name: "TDR Kotelnikov", vendorUrl: "https://www.tokyodawn.net/tdr-kotelnikov/" }
---

# TDR Kotelnikov

## What it is for

A clean mastering compressor with separate release for peaks and for the average level,
flexible stereo linking and very low distortion. It controls dynamics without adding tone. The
free edition is full; the paid one adds extra detection options.

Choose it on a master where colour is unwanted. `nota-compressor` with the clean character and
slow times comes close.

**Install:** free of charge, but only from Tokyo Dawn Labs (tokyodawn.net); its licence does
not allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → side-chain high-pass with slope → stereo sensitivity → detector with peak crest → gain
computer (threshold, soft knee, ratio) → make-up → dry mix → output.

## Parameters that matter

TDR Kotelnikov has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Threshold, ratio and soft knee.**
- **Peak crest** — balance between reacting to peaks and to the average.
- **Attack, release peak and release RMS.**
- **Low-frequency relax (side-chain filter) and stereo sensitivity.**
- **Make-up, dry mix, equal-loudness bypass.**

## Recipes

- **Master:** 1.5:1, knee 6–12 dB, attack 20 ms, peak release 50 ms, RMS release 300 ms, 1–2
  dB.
- **Mix bus:** 2:1, low-frequency relax to 80 Hz, 2 dB.
- **Vocal levelling:** 3:1, crest toward RMS, 3–4 dB, a faster compressor before it.
- **Orchestral or acoustic:** 1.3:1 with a low threshold, so the whole range narrows gently.

## Common mistakes

- **Expecting audible punch or colour:** this is not the tool.
- **Both releases very short:** bass distortion.
- **Deciding without equal loudness:** use its delta and level-matched bypass.

## What to check

- `describe_device` → `identity.plugin` shows TDR Kotelnikov; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
