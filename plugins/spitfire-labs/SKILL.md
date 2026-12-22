---
name: spitfire-labs
description: How to use Spitfire Audio LABS (discontinued, now in Splice INSTRUMENT) in Nota - expression and dynamics, with recipes for soft pianos, strings, textures and lo-fi keys.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [sampled, piano, strings, free, plugin]
targets:
  plugin: { format: VST3, name: "LABS", vendorUrl: "https://splice.com/instrument/labs-instrument" }
---

# Spitfire Audio LABS

## What it is for

A free series, now discontinued, of small sampled instruments with very simple controls: soft
piano, strings, choirs, guitars, textures and experimental sources. The recordings are intimate
and imperfect, which suits ambient, film, indie and lo-fi.

Choose it to keep working on a project that already uses it. For a multisample you own, use
`nota-mosaic`; for one recorded note across the keys, `nota-sampler`.

**Install:** the LABS plug-in was discontinued on 31 October 2026 and its sounds moved to
Splice INSTRUMENT (splice.com), free with a Splice account. Existing installations and projects
keep working. For a new project, install INSTRUMENT or use a sample pack. Neither is in Nota's
plug-in store.

## Signal flow

One sampled preset at a time → dynamics layers (modulation wheel on sustained sounds, velocity
on struck ones) → expression as volume → one large knob, usually reverb → output.

## Parameters that matter

Spitfire Audio LABS has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Expression** — overall volume of the performance, before the track fader.
- **Dynamics** — crossfades between recorded layers on sustained instruments.
- **The main knob** — reverb, release or tightness, depending on the preset.
- **Preset** — changed in the plug-in's window.

## Recipes

- **Soft piano bed:** the soft piano, velocity limited to 30–80 with `nota-velocity`, reverb a
  third up, low-pass at 6 kHz.
- **String swell:** long strings, automate dynamics and expression together over 4 bars, never
  flat.
- **Lo-fi keys:** piano or music box into `nota-vintage` with wow and `nota-crush` lightly.
- **Texture under a verse:** an ambient pack at −20 dB, high-passed at 250 Hz, `nota-chamber`
  on it.

## Common mistakes

- **Static dynamics on strings:** without modulation they sound like an organ. Draw a curve for
  each phrase.
- **Playing outside the recorded range:** silent keys are normal.
- **Quantizing soft piano hard to the grid:** leave 5–20 ms of looseness.

## What to check

- `describe_device` → `identity.plugin` shows LABS; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Silence after opening a project on another computer means that the sound pack is not
  installed there.
