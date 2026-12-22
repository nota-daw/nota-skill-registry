---
name: fabfilter-pro-c-2
description: How to use FabFilter Pro-C 2 in Nota - eight styles, side-chain EQ and range, with recipes for vocals, drum punch, bus glue, ducking and mastering.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, sidechain, mixing, plugin, mastering]
targets:
  plugin: { format: VST3, name: "FabFilter Pro-C 2", vendorUrl: "https://www.fabfilter.com/products/pro-c-2-compressor-plug-in" }
---

# FabFilter Pro-C 2

## What it is for

A clean, very adjustable compressor with eight styles from opto to pumping, a side-chain
equalizer, lookahead, hold, range and a clear gain-reduction display.

Choose it for its styles and display. `nota-compressor` has five characters, side-chain
filters, range, hold and external key, and covers the same recipes.

**Install:** commercial, from FabFilter (fabfilter.com) only. Pro-C 3 is the current version;
this skill targets Pro-C 2. It is not in Nota's plug-in store.

## Signal flow

Input → detector (internal or external side-chain through its EQ) → gain computer (threshold,
ratio, knee, range) → attack, hold and release → wet and dry gain → output.

## Parameters that matter

FabFilter Pro-C 2 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Style** — clean, classic, opto, vocal, mastering, bus, punch, pumping.
- **Threshold, ratio, knee and range** — range limits the maximum reduction.
- **Attack, release (with auto) and hold.**
- **Lookahead and side-chain filters.**
- **Wet and dry gain, and auto gain.**

## Recipes

- **Vocal:** vocal style, 3–6 dB of reduction, side-chain high-pass 100 Hz, auto release.
- **Punchy drums:** punch, 4:1, attack 20–30 ms, release 80 ms, 4 dB.
- **Mix glue:** bus, 2:1, attack 30 ms, auto release, 1–2 dB, side-chain high-pass 90 Hz.
- **Ducking:** pumping, key from the kick, ratio high, range 6–10 dB, release to the 1/4 note.

## Common mistakes

- **Auto gain with a low threshold:** it gets louder and seems better. Match by hand.
- **Attack under 1 ms on drums:** the hit disappears.
- **Ducking without setting a range:** the bass vanishes instead of dipping.

## What to check

- `describe_device` → `identity.plugin` shows FabFilter Pro-C 2; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
