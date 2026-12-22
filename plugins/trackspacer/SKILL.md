---
name: trackspacer
description: How to use Wavesfactory Trackspacer in Nota - spectral ducking from a side-chain, with recipes for vocal over music, kick and bass, dialogue and reverb control.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [sidechain, ducking, mixing, plugin, eq]
targets:
  plugin: { format: VST3, name: "Trackspacer 2.5", vendorUrl: "https://www.wavesfactory.com/audio-plugins/trackspacer/" }
---

# Wavesfactory Trackspacer

## What it is for

A 32-band side-chain equalizer. It measures the spectrum of a key signal and cuts the same
areas from the track it sits on, so one part makes space for the other without the whole track
pumping.

Choose it when the masking area changes, as with a vocal over dense music. For a fixed area use
a keyed band in `nota-dynamic-eq`; for full-range ducking, `nota-shutter` or `nota-compressor`
with its external key.

**Install:** commercial, from Wavesfactory (wavesfactory.com) only. It is not in Nota's plug-in
store.

## Signal flow

Track input and key input → 32-band analysis of the key, limited by low-cut and high-cut
filters → inverse EQ on the track → output.

## Parameters that matter

Wavesfactory Trackspacer has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Amount** — the single main control.
- **Low cut and high cut** — the part of the key's spectrum that counts.
- **Attack and release** — in the advanced panel, with a freeze control.
- **Stereo mode** — left/right or mid/side.

## Recipes

- **Vocal over music:** on the music bus, key from the vocal, amount 15–30 %, range 200 Hz–8
  kHz, mid only so the sides stay full.
- **Kick and bass:** on the bass, key from the kick, range under 150 Hz, 30–50 %, fast attack,
  release 60–100 ms.
- **Voice-over:** on the music, 40 %, slow release so it does not flutter between words.
- **Clear reverb:** on the reverb return, key from the dry vocal, 25 %.

## Common mistakes

- **No key routed:** the plug-in does nothing. Set the side-chain input in Nota first.
- **High amounts on full music:** you hear holes that follow the voice.
- **Placing it on the key track:** it belongs on the track that gives way.

## What to check

- `describe_device` → `identity.plugin` shows Trackspacer 2.5; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Mute the key: the track must return to its full tone.
