# Contributing a skill

1. **Open an issue or pick one.** Genres are tracked in
   [#1](https://github.com/nota-daw/nota-skill-registry/issues/1), plug-ins in
   [#2](https://github.com/nota-daw/nota-skill-registry/issues/2).
2. **Fork and branch.** One pull request per skill or per small group of skills (for example
   one genre group from #1).
3. **Write the skill** in `genres/<id>/`, `plugins/<id>/` or `workflow/<id>/`. Copy an
   existing skill of the same kind as a starting point — `genres/deep-house` and
   `genres/lo-fi-hip-hop` set the pattern for genres.
4. **Run the check** with Python 3: `python3 tools/check.py`. Fix every problem it reports.
5. **Open a pull request.** The `check` workflow must pass and a Nota maintainer
   (CODEOWNERS) must approve before it merges.

## Rules

- **Licence.** Your skill must be `CC-BY-4.0` or `CC0-1.0`, and you must have the right to
  license it. Do not paste text from manuals, books or other sites; describe in your own words.
- **Text and data only.** No scripts, binaries, presets, samples or plug-in files. Link to a
  vendor's page instead.
- **Built-in first.** A genre skill's palette uses only Nota's built-in devices. Plug-ins go
  under *Plug-in alternatives* and link to their plug-in skills.
- **Real names.** Name devices and settings as the README describes, so the check can verify
  them. A setting the check cannot verify (a device with no skill yet) goes in plain text.
- **Concrete over vague.** Give numbers — tempo, swing %, frequencies, LUFS — and patterns an
  agent can play.
- **`devices/` is not edited by hand.** Nota publishes it with each release, from
  `src/managed/Nota.Mcp/Devices/Skills/` in nota-daw/nota. Fix a device skill there.

## Genre skill sections

*Tempo and feel*, *Form*, *Drums*, *Bass and harmony*, *Palette (built-in)*,
*Plug-in alternatives*, *Arrangement*, *Mix and loudness targets*, *Common mistakes*.
