#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Self-test for tools/check.py: copies devices/ and one genre skill into a temporary registry,
breaks them one way at a time, and expects check.py to report each break."""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GENRE = os.path.join(ROOT, "genres", "deep-house", "SKILL.md")


def run(root):
    env = dict(os.environ, NOTA_REGISTRY_ROOT=root)
    out = subprocess.run([sys.executable, os.path.join(HERE, "check.py")], env=env, capture_output=True, text=True)
    return out.returncode, out.stdout


def case(name, edit, expect):
    with tempfile.TemporaryDirectory() as root:
        shutil.copytree(os.path.join(ROOT, "devices"), os.path.join(root, "devices"))
        folder = os.path.join(root, "genres", "deep-house")
        os.makedirs(folder)
        with open(GENRE, encoding="utf-8") as f:
            text = f.read()
        text = edit(text, folder)
        if text is not None:
            with open(os.path.join(folder, "SKILL.md"), "w", encoding="utf-8") as f:
                f.write(text)
        code, out = run(root)
        ok = (code == 0) if expect is None else (code == 1 and expect in out)
        print(("PASS" if ok else "FAIL"), name, "" if ok else "\n" + out)
        return ok


def write(folder, name, data):
    with open(os.path.join(folder, name), "wb") as f:
        f.write(data)


CASES = [
    ("the genre skill passes", lambda t, f: t, None),
    ("unknown device", lambda t, f: t + "\nUse `nota-imaginary`.\n", "no built-in device skill 'nota-imaginary'"),
    ("unknown parameter", lambda t, f: t + "\nSet `nota-keys.notAName`.\n", "nota-keys has no 'notAName'"),
    ("unknown part value", lambda t, f: t + "\nSet `nota-eq-8.band[2].volume`.\n", "nota-eq-8 has no 'band[2].volume'"),
    ("unknown raw name", lambda t, f: t + "\nSet `nota-reverb.Shimmer`.\n", "nota-reverb has no 'Shimmer'"),
    ("missing license", lambda t, f: t.replace("license: CC-BY-4.0\n", ""), "license:"),
    ("other license", lambda t, f: t.replace("license: CC-BY-4.0", "license: MIT"), "license:"),
    ("missing author", lambda t, f: t.replace("author: Nota contributors\n", ""), "author: required"),
    ("bad version", lambda t, f: t.replace("version: 1.0.0", "version: 1.0"), "version:"),
    ("name differs from folder", lambda t, f: t.replace("name: deep-house", "name: deep-house-2"), "must equal the folder name"),
    ("wrong kind", lambda t, f: t.replace("kind: genre", "kind: workflow"), "kind:"),
    ("missing section", lambda t, f: t.replace("## Common mistakes", "## Pitfalls"), "## Common mistakes"),
    ("executable file", lambda t, f: (write(f, "run.exe", b"MZ"), t)[1], "only .md, .json and .txt"),
    ("oversized file", lambda t, f: (write(f, "notes.md", b"x" * (256 * 1024 + 1)), t)[1], "over 256 KB"),
    ("hidden file", lambda t, f: (write(f, ".notes.md", b"x"), t)[1], "hidden files"),
    ("no front matter", lambda t, f: "# Deep House\n", "front matter"),
]

def git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=root, check=True, capture_output=True)


def version_case(name, bump, expect):
    """A changed skill needs a new version: commit a base, change the skill, check from the base."""
    with tempfile.TemporaryDirectory() as root:
        shutil.copytree(os.path.join(ROOT, "devices"), os.path.join(root, "devices"))
        folder = os.path.join(root, "genres", "deep-house")
        os.makedirs(folder)
        shutil.copy(GENRE, folder)
        git(root, "init", "-q", "-b", "main")
        git(root, "add", ".")
        git(root, "commit", "-q", "-m", "base")
        path = os.path.join(folder, "SKILL.md")
        with open(path, encoding="utf-8") as f:
            text = f.read() + "\nOne more line.\n"
        if bump:
            text = text.replace("version: 1.0.0", "version: 1.0.1")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        git(root, "commit", "-q", "-am", "change")
        env = dict(os.environ, NOTA_REGISTRY_ROOT=root)
        out = subprocess.run([sys.executable, os.path.join(HERE, "check.py"), "--changed-from", "HEAD~1"],
                             env=env, capture_output=True, text=True)
        ok = (out.returncode == 0) if expect is None else (out.returncode == 1 and expect in out.stdout)
        print(("PASS" if ok else "FAIL"), name, "" if ok else "\n" + out.stdout)
        return ok


if __name__ == "__main__":
    results = [case(*c) for c in CASES]
    results.append(version_case("changed skill keeps its version", False, "the version must change"))
    results.append(version_case("changed skill with a new version passes", True, None))
    print(f"{sum(results)}/{len(results)} passed")
    sys.exit(0 if all(results) else 1)
