---
name: ssl-native-channel-strip-2
description: How to use SSL Native Channel Strip 2 in Nota - console EQ, compressor and gate in one, with recipes for drums, vocals, guitars and consistent mixes.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [channel-strip, eq, compressor, mixing, plugin]
targets:
  plugin: { format: VST3, name: "SSL Native Channel Strip 2", vendorUrl: "https://www.solidstatelogic.com/" }
---

# SSL Native Channel Strip 2

## What it is for

Solid State Logic's own digital console strip: filters, a four-band EQ that switches between E
and G series curves, a compressor and a gate or expander. It is cleaner than circuit-modelled
strips and gives a fast, consistent way to mix every channel.

Choose it to mix by habit with one layout. The same chain in Nota is `nota-shutter`,
`nota-eq-8` and `nota-compressor`, with named values.

**Install:** commercial, from Solid State Logic (solidstatelogic.com) only. It is not in Nota's
plug-in store.

## Signal flow

Input trim → high-pass and low-pass filters → EQ and dynamics in a selectable order → width and
output trim. Filters or EQ can be put in the compressor's side-chain.

## Parameters that matter

SSL Native Channel Strip 2 has no adapter profile in Nota yet. Find each control below by name
in the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **High-pass and low-pass frequency.**
- **EQ: LF, LMF, HMF, HF gain and frequency; Q for the middle bands; E or G type.**
- **Compressor ratio, threshold, release and fast attack.**
- **Gate or expander range, threshold, release and hold.**
- **Input and output trim.**

## Recipes

- **Snare:** gate range 15 dB, +3 dB at 200 Hz, +4 dB at 5 kHz, ratio 4:1 with the slower
  attack.
- **Lead vocal:** high-pass 90 Hz, −3 dB at 350 Hz, +3 dB shelf at 10 kHz, 3:1 with 4–6 dB of
  reduction.
- **Electric guitar:** high-pass 100 Hz, low-pass 9 kHz, +2 dB at 2 kHz, light compression.
- **Bass:** 4:1, −3 dB at 250 Hz, +2 dB at 800 Hz for definition.

## Common mistakes

- **Fast attack on drums by default:** the hit gets smaller. Use it only to tame peaks.
- **The same settings on every channel:** the layout is constant, the settings are not.
- **Range at maximum on the gate:** 10–20 dB sounds more natural than full silence.

## What to check

- `describe_device` → `identity.plugin` shows SSL Native Channel Strip 2; `notes` says no
  adapter profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
