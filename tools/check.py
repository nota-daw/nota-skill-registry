#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Checks every skill in the registry.

The format follows Nota's SKILL.md contract (nota-daw/nota, specs/143-mcp-skill-registry,
contracts/skill-format.md) and the rules Nota itself applies when it installs a skill:

- front matter: name (= folder), kind (= top folder), description (<= 200 chars), semver
  version, author, license (CC-BY-4.0 or CC0-1.0), tags, targets matching the kind;
- files: SKILL.md present, only .md / .json / .txt, no hidden files or links, each file
  <= 256 KB and the skill <= 1 MB;
- versions: with --changed-from, a skill whose files changed needs a new version, because
  a published archive is never replaced;
- names: every backticked device reference in a genre, plug-in or workflow skill
  (`nota-phaser`, `nota-phaser.stages`, `nota-eq-8.band[2].gainDb`, `nota-valve.Gain`)
  resolves against devices/<id>/profile.json; device skills' own names resolve against
  their profile; plug-in skills' control names resolve against their adapter.json;
- genre skills carry the recommended sections.

Usage: python3 tools/check.py [--changed-from <git ref>] [--allow-devices]
Without --allow-devices, a change under devices/ since <git ref> fails: device skills are
published by Nota's release job, not edited here.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.environ.get("NOTA_REGISTRY_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {"devices": "device", "plugins": "plugin", "genres": "genre", "workflow": "workflow"}
LICENSES = {"CC-BY-4.0", "CC0-1.0"}
EXTENSIONS = {".md", ".json", ".txt"}
FAMILIES = {"audio", "midi", "instrument"}
MAX_FILE, MAX_SKILL = 256 * 1024, 1024 * 1024
ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}$")
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(-((0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)(\.(0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(\+[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?$")
GENRE_SECTIONS = ["Tempo and feel", "Form", "Drums", "Bass and harmony", "Palette (built-in)",
                  "Plug-in alternatives", "Arrangement", "Mix and loudness targets", "Common mistakes"]
BACKTICKED = re.compile(r"`([^`\n]+)`")
# A device reference: a device skill id, optionally followed by one of its names.
DEVICE_REF = re.compile(r"^(nota-[a-z0-9-]+)(?:\.(.+))?$")
# A profile name inside a device skill: value / readout / action / option, or part[i].value.
PROFILE_NAME = re.compile(r"^(?P<name>[a-z][A-Za-z0-9]*)(\[(?P<index>[^\]\s]+)\](\.(?P<value>[a-z][A-Za-z0-9]*))?)?$")
DEVICE_ARGUMENTS = {"values", "part", "partIndex", "raw", "options", "text", "action", "intArg", "id", "group"}
LITERALS = {"true", "false", "null"}


# ---- front matter (the YAML subset Nota reads) ------------------------------------------------

def split_front_matter(text):
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].rstrip() != "---":
        return None, None
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return lines[1:i], "\n".join(lines[i + 1:]).lstrip("\n")
    return None, None


def scalar(text):
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    return text


def strip_comment(line):
    out, quote = [], None
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def split_flow(body):
    items, depth, quote, cur = [], 0, None, []
    for ch in body:
        if quote:
            cur.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        elif ch == "," and depth == 0:
            items.append("".join(cur).strip())
            cur = []
            continue
        cur.append(ch)
    if "".join(cur).strip():
        items.append("".join(cur).strip())
    return items


def value(text):
    text = text.strip()
    if text.startswith("[") and text.endswith("]"):
        return [value(x) for x in split_flow(text[1:-1])]
    if text.startswith("{") and text.endswith("}"):
        out = {}
        for item in split_flow(text[1:-1]):
            if ":" not in item:
                raise ValueError(f"'{item}' is not key: value")
            k, v = item.split(":", 1)
            out[k.strip()] = value(v)
        return out
    return scalar(text)


def read_front_matter(lines):
    result, i = {}, 0
    lines = [strip_comment(l) for l in lines]
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line[0] in " \t" or ":" not in line:
            raise ValueError(f"line '{line.strip()}' is not a top-level key")
        key, rest = line.split(":", 1)
        key, rest = key.strip(), rest.strip()
        i += 1
        if rest:
            result[key] = value(rest)
            continue
        block = []
        while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t"):
            if lines[i].strip():
                block.append(lines[i].strip())
            i += 1
        if block and all(b.startswith("- ") for b in block):
            result[key] = [value(b[2:]) for b in block]
        else:
            nested = {}
            for b in block:
                if ":" not in b:
                    raise ValueError(f"'{b}' under {key} is not key: value")
                k, v = b.split(":", 1)
                nested[k.strip()] = value(v) if v.strip() else {}
            result[key] = nested
    return result


# ---- checks ------------------------------------------------------------------------------------

def load_profiles():
    profiles = {}
    base = os.path.join(ROOT, "devices")
    if os.path.isdir(base):
        for sid in sorted(os.listdir(base)):
            path = os.path.join(base, sid, "profile.json")
            if os.path.isfile(path):
                with open(path, encoding="utf-8") as f:
                    profiles[sid] = json.load(f)
    return profiles


def profile_names(p):
    simple = set(p.get("values", [])) | set(p.get("readouts", [])) | set(p.get("actions", [])) | set(p.get("options", []))
    parts = {k: set(v) for k, v in p.get("parts", {}).items()}
    for vals in parts.values():
        simple |= vals
    return simple, parts


def resolve_profile_name(token, p, allow_arguments):
    """True when token names something the device has: a profile name or a raw parameter name."""
    if token in p.get("raw", []):
        return True
    m = PROFILE_NAME.match(token)
    if not m:
        return None   # not a name's shape: ignored
    simple, parts = profile_names(p)
    if allow_arguments:
        simple |= DEVICE_ARGUMENTS
    if m.group("index"):
        vals = parts.get(m.group("name"))
        return vals is not None and (not m.group("value") or m.group("value") in vals)
    return m.group("name") in simple or m.group("name") in parts


def check_files(folder):
    errors, files, total = [], [], 0
    if os.path.islink(folder):
        return ["the skill folder is a link"], files
    for dirpath, dirnames, filenames in os.walk(folder):
        for d in list(dirnames):
            if os.path.islink(os.path.join(dirpath, d)):
                errors.append(f"{d}: links are not allowed")
                dirnames.remove(d)
        for name in filenames:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, folder).replace("\\", "/")
            files.append(rel)
            if os.path.islink(full):
                errors.append(f"{rel}: links are not allowed")
                continue
            if any(part.startswith(".") for part in rel.split("/")):
                errors.append(f"{rel}: hidden files are not allowed")
            if os.path.splitext(name)[1].lower() not in EXTENSIONS:
                errors.append(f"{rel}: only .md, .json and .txt files are allowed")
            size = os.path.getsize(full)
            total += size
            if size > MAX_FILE:
                errors.append(f"{rel}: {size} bytes, over 256 KB")
    if total > MAX_SKILL:
        errors.append(f"the skill's files add up to {total} bytes, over 1 MB")
    if "SKILL.md" not in files:
        errors.append("SKILL.md is missing")
    return errors, files


def check_skill(top, folder, profiles):
    sid = os.path.basename(folder)
    errors, files = check_files(folder)
    if errors:
        return errors   # nothing is read from a skill whose files fail the check
    with open(os.path.join(folder, "SKILL.md"), encoding="utf-8") as f:
        text = f.read()
    header, body = split_front_matter(text)
    if header is None:
        return ["SKILL.md must start with a '---' front matter block"]
    try:
        fm = read_front_matter(header)
    except ValueError as ex:
        return [f"front matter: {ex}"]

    def text_of(key):
        v = fm.get(key)
        return v if isinstance(v, str) else ""

    name, kind = text_of("name"), text_of("kind")
    if not ID.match(name):
        errors.append(f"name: '{name}' must match {ID.pattern}")
    elif name != sid:
        errors.append(f"name: '{name}' must equal the folder name '{sid}'")
    if kind != KINDS[top]:
        errors.append(f"kind: '{kind}' must be '{KINDS[top]}' under {top}/")
    description = text_of("description")
    if not description:
        errors.append("description: required")
    elif len(description) > 200:
        errors.append(f"description: {len(description)} characters, over 200")
    if not SEMVER.match(text_of("version")):
        errors.append(f"version: '{text_of('version')}' must be a semantic version")
    if not text_of("author"):
        errors.append("author: required")
    if text_of("license") not in LICENSES:
        errors.append(f"license: '{text_of('license')}' must be one of {', '.join(sorted(LICENSES))}")
    tags = fm.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) and t for t in tags):
        errors.append("tags: a list of words")
    if not re.search(r"^# \S", body, re.M):
        errors.append("the body needs a '# Title' heading")

    targets = fm.get("targets", {})
    if targets == "" or targets is None:
        targets = {}
    if not isinstance(targets, dict):
        errors.append("targets: a map")
        targets = {}
    wanted = {"device": "device", "plugin": "plugin", "genre": "genre"}.get(kind)
    if kind == "workflow" and targets:
        errors.append("targets: a workflow skill has none")
    elif wanted and (set(targets) != {wanted}):
        errors.append(f"targets: a {kind} skill has exactly one target, {wanted}")
    if kind == "device" and isinstance(targets.get("device"), dict):
        d = targets["device"]
        p = profiles.get(sid)
        if d.get("family", "audio") not in FAMILIES:
            errors.append("targets.device.family: audio, midi or instrument")
        if p is None:
            errors.append(f"devices/{sid}/profile.json is missing")
        elif str(d.get("kind")) != str(p["kind"]) or d.get("family", "audio") != p["family"]:
            errors.append("targets.device does not match profile.json")
        else:
            for token in dict.fromkeys(BACKTICKED.findall(body)):
                if token in LITERALS:
                    continue
                ok = resolve_profile_name(token, p, allow_arguments=True)
                if ok is False:
                    errors.append(f"`{token}`: not a name {sid} has")
    if kind == "plugin" and isinstance(targets.get("plugin"), dict):
        t = targets["plugin"]
        if not t.get("format") or not t.get("name"):
            errors.append("targets.plugin: format and name are required")
    if kind == "genre" and not (isinstance(targets.get("genre"), str) and ID.match(targets["genre"])):
        errors.append("targets.genre: a genre id (lowercase, digits, hyphens)")

    requires = fm.get("requires", {}) or {}
    if not isinstance(requires, dict):
        errors.append("requires: a map with plugins and packs")
    else:
        for plugin in requires.get("plugins", []) or []:
            if not os.path.isdir(os.path.join(ROOT, "plugins", str(plugin))):
                errors.append(f"requires.plugins: no plug-in skill '{plugin}' in plugins/")

    if kind == "genre":
        headings = set(re.findall(r"^## (.+?)\s*$", body, re.M))
        for section in GENRE_SECTIONS:
            if section not in headings:
                errors.append(f"section '## {section}' is missing")

    if kind != "device":
        errors += check_device_refs(body, profiles)
    if kind == "plugin":
        errors += check_adapter(folder, files, body)
    return errors


def check_device_refs(body, profiles):
    errors = []
    for token in dict.fromkeys(BACKTICKED.findall(body)):
        m = DEVICE_REF.match(token)
        if not m:
            continue
        sid, name = m.group(1), m.group(2)
        p = profiles.get(sid)
        if p is None:
            errors.append(f"`{token}`: no built-in device skill '{sid}' in devices/")
        elif name is not None and resolve_profile_name(name, p, allow_arguments=False) is not True:
            errors.append(f"`{token}`: {sid} has no '{name}'")
    return errors


def check_adapter(folder, files, body):
    if "adapter.json" not in files:
        return []
    errors = []
    try:
        with open(os.path.join(folder, "adapter.json"), encoding="utf-8") as f:
            adapter = json.load(f)
        names = {c["name"] for c in adapter["controls"]}
        ident = adapter["identity"]
        if not ident.get("format") or not ident.get("name") or not ident.get("uidSuffix"):
            errors.append("adapter.json: identity needs format, name and uidSuffix")
    except (ValueError, KeyError, TypeError) as ex:
        return [f"adapter.json: {ex}"]
    # Plug-in control names are quoted as `control: Name`.
    for token in dict.fromkeys(BACKTICKED.findall(body)):
        if token.startswith("control: ") and token[len("control: "):] not in names:
            errors.append(f"`{token}`: not a control in adapter.json")
    return errors


def has_devices(ref):
    out = subprocess.run(["git", "ls-tree", "--name-only", ref, "devices/"], cwd=ROOT, capture_output=True, text=True, check=True)
    return bool(out.stdout.strip())


def changed_paths(ref):
    out = subprocess.run(["git", "diff", "--name-only", f"{ref}...HEAD"], cwd=ROOT, capture_output=True, text=True, check=True)
    return [p for p in out.stdout.splitlines() if p]


def version_at(ref, path):
    """The version in SKILL.md at <ref>, or None when the skill is new."""
    out = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        return None
    header, _ = split_front_matter(out.stdout)
    try:
        return read_front_matter(header or []).get("version")
    except ValueError:
        return None


def check_versions(ref):
    """A published archive is never replaced, so changed files need a new version."""
    errors, seen = [], set()
    for p in changed_paths(ref):
        parts = p.split("/")
        if len(parts) < 3 or parts[0] not in KINDS or (parts[0], parts[1]) in seen:
            continue
        seen.add((parts[0], parts[1]))
        skill = os.path.join(ROOT, parts[0], parts[1], "SKILL.md")
        old = version_at(ref, f"{parts[0]}/{parts[1]}/SKILL.md")
        if old is None or not os.path.isfile(skill):
            continue
        with open(skill, encoding="utf-8") as f:
            header, _ = split_front_matter(f.read())
        try:
            new = read_front_matter(header or []).get("version")
        except ValueError:
            continue
        if new == old:
            errors.append(f"{parts[0]}/{parts[1]}: files changed, so the version must change from {old}")
    return errors


def main(argv):
    allow_devices = "--allow-devices" in argv
    ref = argv[argv.index("--changed-from") + 1] if "--changed-from" in argv else None
    failures = 0
    # The first import of devices/ (none on the base yet) is allowed; later edits come from Nota.
    if ref and not allow_devices and has_devices(ref):
        touched = [p for p in changed_paths(ref) if p.startswith("devices/")]
        if touched:
            print(f"devices/: written by Nota's release job only; this change edits {', '.join(touched[:5])}")
            failures += 1
    if ref:
        for error in check_versions(ref):
            print(error)
            failures += 1
    profiles = load_profiles()
    count = 0
    for top in KINDS:
        base = os.path.join(ROOT, top)
        if not os.path.isdir(base):
            continue
        for sid in sorted(os.listdir(base)):
            folder = os.path.join(base, sid)
            if not os.path.isdir(folder):
                print(f"{top}/{sid}: only skill folders belong here")
                failures += 1
                continue
            if sid.startswith("."):
                continue
            count += 1
            for error in check_skill(top, folder, profiles):
                print(f"{top}/{sid}: {error}")
                failures += 1
    print(f"{count} skills checked, {failures} problems")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
