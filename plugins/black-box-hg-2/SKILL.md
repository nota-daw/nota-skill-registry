---
name: black-box-hg-2
description: How to use Black Box HG-2 in Nota - pentode, triode and parallel saturation, with recipes for mix bus, masters, drums, vocals and bass density.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [saturation, tube, mix-bus, mastering, plugin]
targets:
  plugin: { format: VST3, name: "Black Box Analog Design HG-2", vendorUrl: "https://www.plugin-alliance.com/products/hg-2" }
---

# Black Box Analog Design HG-2

## What it is for

A model of a tube processor with pentode and triode stages in series between transformers, plus
a parallel saturation path, density and an air shelf. It makes a mix feel fuller and louder
without obvious distortion.

Choose it as a bus thickener. `nota-forge` in parallel routing with two soft stages and low
drive is the built-in approach.

**Install:** commercial, from Plugin Alliance (plugin-alliance.com) only. It is not in Nota's
plug-in store.

## Signal flow

Input gain → transformer → pentode → triode → transformer, with a parallel saturation tube
feeding the main path → density → air (a high shelf near 10 kHz) → mix → output.

## Parameters that matter

Black Box Analog Design HG-2 has no adapter profile in Nota yet. Find each control below by
name in the list `describe_device` returns and address it by its stable id; exact names can
differ between versions. What the plug-in does not expose is set in its own editor.

- **Pentode and triode** — more pentode is brighter and harder, more triode softer.
- **Saturation on, amount and frequency focus (low, flat, high).**
- **Density** — how hard the tubes are hit.
- **Air, mix, input and output.**
- **Calibration** — dark, normal or bright.

## Recipes

- **Mix bus:** pentode and triode a little above noon, saturation flat at 20 %, mix 70 %.
- **Master:** density low, air slightly on, matched output.
- **Drum bus:** saturation low-focused, density up.
- **Vocal:** triode more, air on, mix 50 %.

## Common mistakes

- **No level match:** it always gets louder.
- **Before the final balance is right:** thickening hides problems.
- **Air with an already bright mix:** harsh cymbals.

## What to check

- `describe_device` → `identity.plugin` shows Black Box Analog Design HG-2; `notes` says no
  adapter profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
