---
name: izotope-trash
description: How to use iZotope Trash in Nota - blending distortion types and convolved spaces, with recipes for growls, drums, vocals, guitars and sound design.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [distortion, multiband, convolution, sound-design, plugin]
targets:
  plugin: { format: VST3, name: "Trash", vendorUrl: "https://izotope.com/products/trash" }
---

# iZotope Trash

## What it is for

A creative distortion revived in 2024: up to three bands, each blending four distortion types
on an XY pad, then a convolution section with speakers, rooms and odd objects, and an
envelope-driven filter.

Choose it for extreme and unusual tones. `nota-forge` covers normal saturation, and
`nota-chamber` convolves with your own impulses.

**Install:** commercial, from iZotope (izotope.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → optional bands → Trash (four algorithms mixed on the pad) → Convolve (four impulses
mixed on a pad) → envelope filter → limiter → mix → output.

## Parameters that matter

iZotope Trash has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Drive per band and the pad position (X and Y).**
- **Distortion types in the corners.**
- **Convolve pad position and mix.**
- **Envelope amount.**
- **Global mix, output and auto gain.**

## Recipes

- **Growl:** middle band with fold and clip types, automate the pad in 1/8 steps, low band
  bypassed.
- **Drum character:** convolve a small speaker at 30 %, drive low.
- **Phone vocal:** convolve a handset, no low band, mix automated for one line.
- **Industrial pad:** heavy drive into a metal impulse, then `nota-reverb`.

## Common mistakes

- **Distorting the full range:** protect the band under 120 Hz.
- **Auto gain trusted fully:** meter the output.
- **Older Trash 2 presets expected to match:** the new version is a different design.

## What to check

- `describe_device` → `identity.plugin` shows Trash; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
