---
name: arturia-pigments
description: How to use Arturia Pigments in Nota - its engines and filters, colour-coded modulation, macros and sequencer, with recipes for evolving pads, plucks and basses.
kind: plugin
version: 1.0.0
author: Nota contributors
license: CC-BY-4.0
tags: [synth, wavetable, granular, plugin, pad]
targets:
  plugin: { format: VST3, name: "Pigments", vendorUrl: "https://www.arturia.com/products/software-instruments/pigments/overview" }
---

# Arturia Pigments

## What it is for

A software synthesizer with two main engines that can each be analog, wavetable, sample and
granular, or harmonic (additive), plus a utility engine for noise and a sub oscillator. Its
strength is modulation: almost every control can take several sources, shown directly on the
knob.

Choose it when one patch should combine different kinds of synthesis or move constantly. For a
single wavetable sound Nota Aurora is enough, for granular textures Nota Grain, for plain
subtractive sounds Nota Volt.

**Install:** commercial, from Arturia (arturia.com) only. It is not in Nota's plug-in store.

## Signal flow

Engines 1 and 2 and the utility engine → filter 1 and filter 2 (serial, parallel or a blend,
with a send level per engine) → amplifier → two insert effect buses and one send bus → output.
Envelopes, LFOs, function generators, random sources and combinators feed the modulation strip;
a sequencer and arpeggiator can generate the notes.

## Parameters that matter

Arturia Pigments has no adapter profile in Nota yet. Find each control below by name in the
list `describe_device` returns and address it by its stable id; exact names can differ between
versions. What the plug-in does not expose is set in its own editor.

- **Engine type and volume** — for each engine; mute the unused one.
- **Wavetable position, grain position or harmonic content** — the main timbre control of each
  engine type.
- **Filter 1 and 2 cutoff, and the filter routing** — brightness and body.
- **Macros 1–4** — what preset designers expose. Automate these first.
- **Sequencer or arpeggiator mode** — off, arpeggiator or sequencer. It decides whether held
  chords stay chords.

## Recipes

- **Evolving pad:** engine 1 wavetable with a slow function on the position, engine 2 granular
  from a texture sample at low level, both into a low-pass filter; attack 1 s, release 3 s;
  automate macro 1 over 16 bars.
- **Soft pluck:** harmonic engine, decay 300 ms and no sustain, velocity to brightness, a short
  delay on the send bus.
- **Bass with movement:** analog engine with one saw plus the utility sub, second engine
  wavetable high-passed so that only the sub holds the low end, LFO synced to 1/8 on filter 2.
- **Generative line:** sequencer on with a scale chosen and moderate probability; record the
  result to audio once a good take appears.

## Common mistakes

- **Running Pigments' sequencer and `nota-arp` together:** two generators on one part give
  unpredictable rhythms. Use one.
- **All three effect buses full:** presets often carry their own reverb and delay. Lower them
  before adding Nota's sends.
- **Automating a control that already has modulation:** the automation moves the base value
  only and the result is hard to predict; use a macro.

## What to check

- `describe_device` → `identity.plugin` shows Pigments; `notes` says no adapter profile applies
  (expected until one is added).
- `get_device_state` after an edit: the values you set read back.
- Tempo sync: change the project tempo briefly and confirm that LFOs and sequencer follow.
