---
name: pianoteq
description: How to use Modartt Pianoteq in Nota - physical models, condition, microphones and pedalling, with recipes for classical, pop, jazz and cinematic pianos.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [piano, physical-modelling, keys, plugin, classical]
targets:
  plugin: { format: VST3, name: "Pianoteq 8", vendorUrl: "https://www.modartt.com/pianoteq" }
---

# Modartt Pianoteq

## What it is for

Physically modelled pianos, electric pianos and tuned percussion. Nothing is sampled, so it
loads at once, needs little disk space, responds to every velocity and models half-pedalling
and string resonance.

Choose it for exposed, expressive piano parts and a wide choice of instruments. For electric
piano `nota-keys` is modelled too and needs no plug-in.

**Install:** commercial, from Modartt (modartt.com) only; a trial with some silent keys exists.
Version 9 is the current one, and this skill also applies to 8, whose name it targets. It is
not in Nota's plug-in store.

## Signal flow

Note and velocity → hammer → strings with sympathetic resonance and pedals → soundboard →
virtual microphones, up to five, or a binaural or player position → effects and reverb →
output.

## Parameters that matter

Modartt Pianoteq has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Condition** — from freshly tuned to worn. Small amounts make it human.
- **Hammer hardness** at soft, medium and loud — the tone at each dynamic.
- **Dynamics** — the loudness range between soft and hard notes.
- **Sustain pedal (CC 64)** — continuous values work as half-pedal.
- **Lid position, microphone choice, reverb and width.**

## Recipes

- **Classical solo:** a concert grand, dynamics high, microphones at a distance, hall reverb
  around 2 s, no compression.
- **Pop piano in a band:** close microphones, dynamics reduced, hammer a bit harder,
  `nota-eq-8` high-pass at 100 Hz and a light cut at 300 Hz.
- **Jazz trio:** a smaller grand, condition slightly up, stereo width 70 %, short room.
- **Cinematic felt:** softest hammers, low velocities, long pedal, `nota-chamber`; layer a
  quiet pad.

## Common mistakes

- **The sustain pedal never lifted:** change it with each chord, a little after the notes.
- **Uniform velocity:** the model has 127 different sounds. Shape phrases and keep the melody
  10–20 above the accompaniment.
- **Reverb inside and in Nota:** turn off the internal one when using a shared send.

## What to check

- `describe_device` → `identity.plugin` shows Pianoteq 8; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
