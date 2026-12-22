---
name: soothe2
description: How to use oeksound soothe2 in Nota - automatic resonance suppression, with recipes for harsh vocals, cymbals, guitars and side-chained space, and how not to overuse it.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [resonance, de-harsh, vocal, mixing, plugin]
targets:
  plugin: { format: VST3, name: "soothe2", vendorUrl: "https://oeksound.com/plugins/soothe2/" }
---

# oeksound soothe2

## What it is for

A dynamic resonance suppressor. It listens for narrow peaks that stick out of the surrounding
spectrum and turns down only those, only while they happen. It fixes harsh vocals, sharp
cymbals, boxy guitars and ringing rooms without many EQ bands.

Choose it when harshness moves from note to note. If the problem stays at one or two
frequencies, `nota-dynamic-eq` solves it with less effect on the rest. The open-source
`dyers-dynamic-resonance-suppressor` is in Nota's plug-in store.

**Install:** commercial, from oeksound (oeksound.com) only. soothe3 is the current version;
this skill is for soothe2. It is not in Nota's plug-in store.

## Signal flow

Input → detection shaped by an EQ-like graph (raise a node to treat that area more) → many
narrow dynamic cuts → mix and trim → output. An external side-chain can be the detector.

## Parameters that matter

oeksound soothe2 has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Depth** — how much is reduced. Start here.
- **Sharpness and selectivity** — how narrow the cuts are and how much must stick out to count.
- **Attack and release.**
- **Mode: soft or hard** — soft follows the input level, hard reacts to peaks whatever the
  level.
- **Delta** — hear only what is removed. **Mix** — restore some of it.

## Recipes

- **Harsh vocal:** graph raised at 2.5–6 kHz only, soft mode, 2–4 dB of reduction on loud
  words, attack fast.
- **Overheads:** 5–12 kHz, sharpness low, depth until the ring softens, then a third less.
- **Room for a vocal:** on the music bus, side-chained from the vocal, 1–4 kHz, 1–2 dB.
- **Boxy acoustic guitar:** 150–500 Hz, slow release.

## Common mistakes

- **Setting it on a solo track until it is smooth:** in the mix the sound is dull and lifeless.
- **Full-range treatment on everything:** removes the character that tells sounds apart.
- **A higher quality setting live on many tracks:** heavy CPU. Raise it for the render.

## What to check

- `describe_device` → `identity.plugin` shows soothe2; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- With delta on you should hear only the unpleasant part. Words or notes in it mean depth is
  too high.
