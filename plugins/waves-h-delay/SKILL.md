---
name: waves-h-delay
description: How to use Waves H-Delay in Nota - filtered echoes with analog modes and modulation, with recipes for vocals, slapback, dub, flanging and lo-fi repeats.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [delay, analog, vocal, modulation, plugin]
targets:
  plugin: { format: VST3, name: "H-Delay Stereo", vendorUrl: "https://www.waves.com/plugins/h-delay-hybrid-delay" }
---

# Waves H-Delay

## What it is for

A straightforward delay with tempo sync, filters, feedback up to self-oscillation, ping-pong,
modulation, four analog character settings and a lo-fi switch. It is a standard in pop and
hip-hop vocal chains.

Choose it if you already work with it. `nota-delay` covers all its main functions; for the
flanger use `nota-flanger`.

**Install:** commercial, from Waves (waves.com) only. It is not in Nota's plug-in store.

## Signal flow

Input → delay (BPM, ms or host) → high-pass and low-pass → analog stage and lo-fi → modulation
→ feedback → dry/wet → output.

## Parameters that matter

Waves H-Delay has no adapter profile in Nota yet. Find each control below by name in the list
`describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Delay time and sync mode.**
- **Feedback.**
- **High-pass and low-pass filters.**
- **Modulation depth and rate.**
- **Analog mode, lo-fi, ping-pong, dry/wet, output.**

## Recipes

- **Pop vocal:** host 1/4, feedback 20 %, filters 300 Hz–4 kHz, on a send.
- **Rap ad-lib:** 1/8, lo-fi on, ping-pong, feedback 35 %.
- **Slap:** 100 ms, feedback 0, low-pass 6 kHz.
- **Dub sweep:** move the time knob while the feedback is about 70 %.

## Common mistakes

- **Analog mode noise:** it adds hiss and hum. Set analog off when it is not wanted.
- **Dry/wet as an insert at 50 %:** the vocal loses focus.
- **Feedback above unity forgotten in automation:** the level climbs.

## What to check

- `describe_device` → `identity.plugin` shows H-Delay Stereo; `notes` says no adapter profile
  applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
