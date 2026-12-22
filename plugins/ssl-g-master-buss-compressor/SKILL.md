---
name: ssl-g-master-buss-compressor
description: How to use the SSL G-Master Buss Compressor in Nota - bus glue with stepped settings, with recipes for mix bus, drum bus, parallel drums and piano.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [compressor, bus, glue, mixing, plugin]
targets:
  plugin: { format: VST3, name: "SSLGComp Stereo", vendorUrl: "https://www.waves.com/plugins/ssl-g-master-buss-compressor" }
---

# SSL G-Master Buss Compressor (Waves)

## What it is for

A model of the VCA compressor in the centre of a British console. A few decibels on a mix or
drum bus make the parts move together. This skill targets the Waves version; Solid State Logic
and others make their own with the same controls.

Choose it if its tone is familiar to you. `nota-compressor` with the glue character uses the
same ideas.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Stereo input → shared detector (with a side-chain filter on some versions) → VCA → make-up →
output.

## Parameters that matter

SSL G-Master Buss Compressor (Waves) has no adapter profile in Nota yet. Find each control
below by name in the list `describe_device` returns and address it by its stable id; exact
names can differ between versions. What the plug-in does not expose is set in its own editor.

- **Threshold** — lower it until the needle moves the wanted amount.
- **Ratio** — 2, 4 or 10.
- **Attack** — 0.1 to 30 ms.
- **Release** — 0.1 to 1.2 s or auto.
- **Make-up; the automatic fade function** where present, kept off.

## Recipes

- **Mix bus:** 2:1 or 4:1, attack 30 ms, auto release, 1–3 dB of reduction, mixed into from
  early on.
- **Drum bus:** 4:1, attack 10 ms, release 0.1 s, 3–4 dB.
- **Parallel drums:** 10:1, attack 0.1 ms, release 0.1 s, heavy reduction, return under the dry
  drums.
- **Pop piano:** 4:1, attack 10 ms, release 0.3 s, 3 dB.

## Common mistakes

- **The kick makes the whole mix pump:** use a side-chain high-pass at 60–100 Hz or raise the
  threshold.
- **Adding it at the end of the mix:** balances change. Put it on earlier.
- **More than 4 dB all the time on the master:** the chorus stops growing.

## What to check

- `describe_device` → `identity.plugin` shows SSLGComp Stereo; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- The name in the plug-in list: other makers' versions have other names, and this skill's
  target matches only the Waves stereo one.
