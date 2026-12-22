---
name: tdr-nova
description: How to use the free TDR Nova in Nota - four dynamic EQ bands with side-chain, with recipes for de-essing, boom control, vocal polish and bus compression.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, dynamic-eq, free, mixing, plugin]
targets:
  plugin: { format: VST3, name: "TDR Nova", vendorUrl: "https://www.tokyodawn.net/tdr-nova/" }
---

# TDR Nova

## What it is for

A parallel dynamic equalizer: four main bands plus high-pass and low-pass filters, where each
band can also compress its range. It works as an EQ, dynamic EQ, multiband or wideband
compressor. The free edition is complete; a paid one adds bands and automation helpers.

Choose it to keep a mix portable across hosts. `nota-dynamic-eq` has eight dynamic bands with
named values and is the first choice inside Nota.

**Install:** free of charge, but only from Tokyo Dawn Labs (tokyodawn.net); its licence does
not allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → high-pass and low-pass → four bands in parallel, each with static gain and a threshold
section, plus a wideband section → dry mix → output gain. The detector can use an external
side-chain.

## Parameters that matter

TDR Nova has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Band frequency, Q, gain and type.**
- **Band threshold, ratio, attack and release** — active when the band's dynamics are on.
- **Wideband threshold and ratio.**
- **Dry mix and output gain; equal-loudness matching.**

## Recipes

- **De-esser:** band 4 at 6–8 kHz, Q about 2, threshold for 3–5 dB on "s", attack 1 ms, release
  50 ms.
- **Boom control:** band 1 at 120 Hz on acoustic guitar, 3 dB when the low string rings.
- **Vocal polish:** high-pass 90 Hz, dynamic dip at 300 Hz, static +1.5 dB at 10 kHz.
- **Mix bus:** wideband 1.5:1 with 1 dB of reduction and side-chain low cut.

## Common mistakes

- **Band dynamics on with threshold too low:** a permanent cut that looks dynamic. Watch the
  band move.
- **Judging it with level differences:** use the equal-loudness bypass.
- **A narrow dynamic cut with very fast release on bass:** it distorts. Raise release to 80 ms
  or more.

## What to check

- `describe_device` → `identity.plugin` shows TDR Nova; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
