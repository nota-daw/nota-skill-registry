---
name: youlean-loudness-meter-2
description: How to use the free Youlean Loudness Meter 2 in Nota - integrated, short-term and true peak with a history, with recipes for streaming, dynamics and broadcast checks.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [loudness, lufs, metering, free, plugin]
targets:
  plugin: { format: VST3, name: "Youlean Loudness Meter 2", vendorUrl: "https://youlean.co/youlean-loudness-meter/" }
---

# Youlean Loudness Meter 2

## What it is for

A loudness meter with a history graph: integrated, short-term and momentary LUFS, loudness
range and true peak, with presets for platforms and broadcast. The free version is enough for
music; the paid one adds reports and more views.

Choose it for the graph and reports. `nota-ceiling` and `nota-level` give integrated loudness
and true peak as values that an agent can read.

**Install:** free of charge, but only from Youlean (youlean.co); its licence does not allow
redistribution, so it is not in Nota's plug-in store.

## Signal flow

Input → loudness measurement (ITU-R BS.1770) → statistics and graph; audio passes unchanged.

## Parameters that matter

Youlean Loudness Meter 2 has no adapter profile in Nota yet. Find each control below by name in
the list `describe_device` returns and address it by its stable id; exact names can differ
between versions. What the plug-in does not expose is set in its own editor.

- **Preset** — target level and limits.
- **Reset** — start a new measurement.
- **Gating and time scale** of the graph.

## Recipes

- **Streaming master:** last in the chain, reset, play the entire song, note integrated and
  true peak.
- **Section contrast:** the short-term curve should rise 1–3 LU from verse to chorus.
- **Album consistency:** compare the loudest sections of the songs, not only integrated values.
- **Broadcast:** a −23 LUFS (EBU R128) or −24 LKFS preset, true peak within its limit.

## Common mistakes

- **Measuring a part of the song:** integrated loudness needs all of it, from a reset.
- **Placed before the limiter:** the numbers are of something else.
- **Making every song −14 LUFS:** it is a playback level, not a rule; see the genre skill's
  range.

## What to check

- `describe_device` → `identity.plugin` shows Youlean Loudness Meter 2; `notes` says no adapter
  profile applies (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Its reading against `nota-ceiling` over the same passage: they should agree within about 0.2
  LU.
