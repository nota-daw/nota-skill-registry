# Nota skill registry

Reference notes for agents that make music in [Nota](https://github.com/nota-daw/nota) over
MCP or through its in-app Assistant. A **skill** is a folder with a `SKILL.md` — Markdown with
a short front matter — and, for plug-ins, an `adapter.json`. Skills are text and data only:
no code, no audio, no plug-in binaries.

| Folder | Kind | What it holds |
|---|---|---|
| `devices/` | device | How to use each built-in Nota device, plus `profile.json` with the names the device takes. **Published by Nota's release job; do not edit by hand.** |
| `genres/` | genre | How to write a genre with Nota's built-in devices: tempo and feel, form, drums, bass and harmony, palette, arrangement, mix and loudness targets |
| `plugins/` | plugin | How to use a hosted plug-in, with an adapter profile that names its controls |
| `workflow/` | workflow | Production workflows: gain staging, mixing order, bus processing, mastering, stems |

Nota ships its device skills built in. It lists, searches and reads skills with the MCP tools
`list_skills`, `search_skills` and `get_skill`; installing skills from this registry comes
with a later Nota release.

## Publishing

The `publish` workflow runs on `main` only. It builds one zip per skill version and uploads it
to the `skills` release, then publishes the index Nota reads:

```
https://nota-daw.github.io/nota-skill-registry/index.json
```

Each index entry carries the skill's kind, version, title, summary, tags, targets, licence,
author, and the archive's URL, size and sha256. A published archive is never replaced, so
**a change to a skill needs a new `version`**; the check enforces it on pull requests.
`python3 tools/publish.py build --out dist` builds the same index and archives locally.

## Format

The format is defined in Nota's spec:
[`specs/143-mcp-skill-registry/contracts/skill-format.md`](https://github.com/nota-daw/nota/blob/develop/specs/143-mcp-skill-registry/contracts/skill-format.md).

```yaml
---
name: deep-house                  # the folder name; lowercase, digits, hyphens
description: One line, at most 200 characters.
kind: genre                       # device | plugin | genre | workflow (matches the top folder)
version: 1.0.0                    # semantic version of the skill
author: Your name
license: CC-BY-4.0                # CC-BY-4.0 or CC0-1.0
tags: [house, electronic]
targets:
  genre: deep-house               # device: { family, kind, version } | plugin: { format, name, uid } | genre: <id>
---
# Title
```

**Naming devices.** Genre, plug-in and workflow skills name built-in devices in backticks by
their device skill id, and their settings as `id.name`:

- `nota-keys` — a device;
- `nota-keys.model` — a value it takes in units (`set_device_params` `values`);
- `nota-eq-8.band[2].gainDb` — a value of one of its parts;
- `nota-reverb.Decay` — a raw parameter, by the name Nota shows.

The check resolves every such name against `devices/<id>/profile.json`, so a skill cannot
name a device or a parameter Nota does not have. Devices without a skill here yet (for
example Nota Volt, Nota Rhythm) are named in plain text.

## Checks

`python3 tools/check.py` validates every skill: the front matter, licence and author, the
allowed files (`.md`, `.json`, `.txt`; no hidden files or links; 256 KB per file, 1 MB per
skill), the names above, the sections a genre skill needs, plug-in control names against
`adapter.json` (quoted as `` `control: Filter 1 Freq` ``), and that a changed skill has a new
version. `python3 tools/test_check.py` tests the check itself. The `check` workflow runs
both on every pull request.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Every change is a pull request reviewed by a Nota
maintainer.

## Licence

Skills are licensed under [CC-BY-4.0](LICENSE) unless their front matter says `CC0-1.0`. The
tools under `tools/` are CC0-1.0.
