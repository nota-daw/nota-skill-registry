---
name: kickstart-2
description: How to use Nicky Romero Kickstart 2 in Nota - one-knob ducking with curves, band split and audio trigger, with recipes for bass, pads, reverb returns and trap.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [sidechain, ducking, edm, plugin, mixing]
targets:
  plugin: { format: VST3, name: "Kickstart 2", vendorUrl: "https://www.kickstart-plugin.com/" }
---

# Nicky Romero Kickstart 2

## What it is for

A simple volume ducker with 16 curves: it lowers the track on every beat, or whenever the kick
plays, so the kick is heard. A band split can duck only the lows.

Choose it for a quick setup on many tracks. `nota-shutter` in pattern mode or with an external
key, or `nota-compressor` keyed from the kick, needs no plug-in.

**Install:** commercial, from Cableguys (kickstart-plugin.com) only. It is not in Nota's
plug-in store.

## Signal flow

Trigger (tempo sync, MIDI or audio from the kick) → volume curve of a set length → optional low
band only → mix → output.

## Parameters that matter

Nicky Romero Kickstart 2 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Mix** — depth of ducking.
- **Curve** — how quickly the sound returns.
- **Length and loop.**
- **Trigger mode.**
- **Band split frequency.**

## Recipes

- **House bass:** sync 1/4, mix 100 %, a medium curve.
- **Pad:** mix 50–70 %, a slow curve for audible pump.
- **Trap 808 under a broken kick:** audio trigger, short length, band split at 150 Hz.
- **Reverb return:** mix 60 %, to clear the beat.

## Common mistakes

- **Sync mode with a kick that is not four on the floor:** ducking without a kick. Use audio or
  MIDI trigger.
- **On the kick itself or the whole master:** the kick gets quieter too.
- **Same depth on all tracks:** vary it: bass deep, others lighter.

## What to check

- `describe_device` → `identity.plugin` shows Kickstart 2; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
