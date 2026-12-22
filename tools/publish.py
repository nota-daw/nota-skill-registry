#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Builds the registry index Nota reads, and the archive of every skill version.

    python3 tools/publish.py build --out dist [--release skills]

- Each skill becomes `<id>-<version>.zip`: its files at the archive root, stored (no
  compression) with fixed timestamps and in sorted order, so the same files always give the
  same bytes and the same sha256.
- `dist/index.json` lists every skill with its kind, version, title, summary, tags, targets,
  requires, licence, author, and the archive's URL, size and sha256
  (nota-daw/nota, specs/143-mcp-skill-registry, contracts/skill-format.md).
- With `--release <tag>`, archives are uploaded to that GitHub release (created if missing)
  with the gh CLI. An archive already there is never replaced: if its bytes differ from the
  rebuilt one, the skill changed without a new version and the build fails.

Run it on `main` only (the publish workflow does); Nota fetches nothing else.
"""
import datetime
import hashlib
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402  (the same front-matter reader and rules)

REPO = os.environ.get("GITHUB_REPOSITORY", "nota-daw/nota-skill-registry")
STAMP = (1980, 1, 1, 0, 0, 0)


def number(v):
    return int(v) if isinstance(v, str) and v.isdigit() else v


def clean(v):
    if isinstance(v, dict):
        return {k: clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [clean(x) for x in v]
    return number(v)


def archive(folder):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        for name in sorted(os.listdir(folder)):
            info = zipfile.ZipInfo(name, STAMP)
            info.external_attr = 0o644 << 16
            with open(os.path.join(folder, name), "rb") as f:
                z.writestr(info, f.read())
    return buf.getvalue()


def skills():
    for top in check.KINDS:
        base = os.path.join(check.ROOT, top)
        if not os.path.isdir(base):
            continue
        for sid in sorted(os.listdir(base)):
            folder = os.path.join(base, sid)
            if os.path.isdir(folder) and not sid.startswith("."):
                yield top, sid, folder


def entry(sid, folder, data, base_url):
    with open(os.path.join(folder, "SKILL.md"), encoding="utf-8") as f:
        header, body = check.split_front_matter(f.read())
    fm = check.read_front_matter(header)
    title = next((l[2:].strip() for l in body.split("\n") if l.startswith("# ")), sid)
    requires = fm.get("requires") or {}
    return {
        "id": sid,
        "kind": fm["kind"],
        "version": fm["version"],
        "title": title,
        "summary": fm["description"],
        "tags": fm.get("tags") or [],
        "targets": clean(fm.get("targets") or {}),
        "requires": {"plugins": requires.get("plugins") or [], "packs": requires.get("packs") or []},
        "license": fm["license"],
        "author": fm["author"],
        "url": f"{base_url}/{sid}-{fm['version']}.zip",
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def gh(*args, check_=True):
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=check_)


def release_assets(tag):
    if gh("release", "view", tag, "--repo", REPO, check_=False).returncode != 0:
        gh("release", "create", tag, "--repo", REPO, "--title", "Skill archives",
           "--notes", "One zip per skill version. Built by the publish workflow from main; index.json on Pages lists them.")
        return set()
    out = gh("release", "view", tag, "--repo", REPO, "--json", "assets")
    return {a["name"] for a in json.loads(out.stdout)["assets"]}


def build(out, tag):
    if check.main([]) != 0:
        print("publish: the registry does not pass tools/check.py")
        return 1
    os.makedirs(out, exist_ok=True)
    base_url = (f"https://github.com/{REPO}/releases/download/{tag}" if tag
                else pathlib.Path(os.path.abspath(os.path.join(out, "archives"))).as_uri())
    existing = release_assets(tag) if tag else set()
    entries, failures = [], 0
    with tempfile.TemporaryDirectory() as tmp:
        for top, sid, folder in skills():
            data = archive(folder)
            e = entry(sid, folder, data, base_url)
            name = f"{sid}-{e['version']}.zip"
            path = os.path.join(tmp, name)
            with open(path, "wb") as f:
                f.write(data)
            if not tag:
                os.makedirs(os.path.join(out, "archives"), exist_ok=True)
                with open(os.path.join(out, "archives", name), "wb") as f:
                    f.write(data)
            elif name in existing:
                got = os.path.join(tmp, "published-" + name)
                gh("release", "download", tag, "--repo", REPO, "--pattern", name, "--output", got)
                with open(got, "rb") as f:
                    if f.read() != data:
                        print(f"{top}/{sid}: {name} is already published with other content; raise the version")
                        failures += 1
            else:
                gh("release", "upload", tag, path, "--repo", REPO)
                print(f"uploaded {name}")
            entries.append(e)
    if failures:
        return 1
    index = {"schema": 1,
             "generated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "skills": entries}
    with open(os.path.join(out, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"index.json: {len(entries)} skills")
    return 0


def main(argv):
    if not argv or argv[0] != "build" or "--out" not in argv:
        print(__doc__)
        return 2
    out = argv[argv.index("--out") + 1]
    tag = argv[argv.index("--release") + 1] if "--release" in argv else None
    return build(out, tag)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
