---
name: valhalla-supermassive
description: How to use the free Valhalla Supermassive in Nota - warped delay networks for huge spaces, with recipes for ambient swells, vocal throws, synced echoes and drones.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [reverb, delay, ambient, free, plugin]
targets:
  plugin: { format: VST3, name: "ValhallaSupermassive", vendorUrl: "https://valhalladsp.com/shop/reverb/valhalla-supermassive/" }
---

# Valhalla Supermassive

## What it is for

A free delay and reverb for very large, slowly evolving spaces. Its modes, named after
constellations, differ in attack, density and length, from echoes to clouds that take many
seconds to form.

Choose it for sounds larger than any room. `nota-chamber` with shimmer and freeze is the
built-in for ambient tails, and `nota-delay` with diffusion for soft echoes.

**Install:** free of charge, but only from Valhalla DSP (valhalladsp.com); its licence does not
allow redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → pre-delay network of feedback delays → warp turns echoes into reverb → modulation → EQ
→ mix.

## Parameters that matter

Valhalla Supermassive has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Mode** — how the sound builds and decays.
- **Delay (ms or synced), warp and feedback.**
- **Density** — from separate repeats to smooth.
- **Modulation rate and depth.**
- **High cut, low cut, width and mix.**

## Recipes

- **Swell behind a guitar:** a slow-attack mode, feedback 60 %, mix 35 %, low cut 200 Hz.
- **Vocal throw:** on a send, one word automated in, feedback 70 %.
- **Synced echo:** warp 0, density 0, delay 1/8 dotted, feedback 40 %.
- **Drone:** one chord, feedback 90 % or more, then resample and place under the intro.

## Common mistakes

- **Judging the first second:** some modes start late. Wait.
- **Insert at 50 % on rhythmic parts:** the groove is lost. Use a send with `nota-shutter`
  ducking.
- **High feedback left running at a section change:** automate feedback or the send down.

## What to check

- `describe_device` → `identity.plugin` shows ValhallaSupermassive; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
