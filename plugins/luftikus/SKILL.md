---
name: luftikus
description: How to use the free Luftikus EQ in Nota - fixed bands and a high boost for air, with recipes for vocals, guitars, drums and mix bus, and level pitfalls.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [eq, air, free, open-source, plugin]
targets:
  plugin: { format: VST3, name: "Luftikus", vendorUrl: "https://www.kvraudio.com/product/luftikus-by-lkjb" }
---

# Luftikus

## What it is for

A free, open-source equalizer by lkjb in the manner of a Maag EQ4: four fixed bells at 10, 40,
160 and 640 Hz, a shelf at 2.5 kHz and a boost-only high shelf selectable from 2.5 to 40 kHz.

Choose it to hear what an air band does without paying. One wide high shelf in `nota-eq-8`
gives the same result and does not depend on an old build.

**Install:** free (GPL), from lkjb; the KVR Audio product page links to the download. It is not
in Nota's plug-in store. Builds are old and may not load on every system.

## Signal flow

Input → fixed bands → high boost → optional analog and mastering modes, which limit the range
or add interaction → output with keep-gain compensation.

## Parameters that matter

Luftikus has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **High boost amount and its frequency** — 2.5, 5, 10, 20 or 40 kHz.
- **2.5 kHz shelf.**
- **640, 160, 40 and 10 Hz gains.**
- **Keep gain** — subtracts the common level so that a boost does not only get louder.
- **Mastering mode** — smaller steps.

## Recipes

- **Vocal air:** 20 kHz boost 3–5, 640 Hz −1, a de-esser after it with `nota-dynamic-eq`.
- **Dull acoustic guitar:** 10 kHz boost 2, 160 Hz −2.
- **Drum overheads:** 40 kHz boost 4, 640 Hz −2.
- **Mix bus:** mastering mode, 40 kHz boost 2, 40 Hz +0.5.

## Common mistakes

- **Comparing without keep gain:** louder always wins.
- **The boost over noisy recordings:** hiss comes up first.
- **A project that must open elsewhere:** use `nota-eq-8`.

## What to check

- `describe_device` → `identity.plugin` shows Luftikus; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
