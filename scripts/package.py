#!/usr/bin/env python3
"""Build claude.ai-ready skill zips.

claude.ai uploads one skill per zip, with the skill folder at the top level of the archive
(Settings > Capabilities > Skills > Upload). This script writes:

  dist/<skill>.zip          one per skill, e.g. dist/bylint.zip
  dist/inkhook-all.zip      every skill folder in one archive, for unzipping into a skills directory

Usage: python scripts/package.py [--out dist]
"""
import argparse
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
SKIP_DIRS = {"__pycache__"}
SKIP_EXT = (".pyc",)


def frontmatter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---", text.replace("\r\n", "\n"), re.S)
    if not m:
        raise SystemExit("%s: missing frontmatter" % path)
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def validate(name):
    fm = frontmatter(os.path.join(SKILLS, name, "SKILL.md"))
    if fm.get("name") != name:
        raise SystemExit("%s: frontmatter name %r does not match folder" % (name, fm.get("name")))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        raise SystemExit("%s: name must be lowercase letters, digits and hyphens, 64 chars max" % name)
    d = fm.get("description", "")
    if not d or len(d) > 1024:
        raise SystemExit("%s: description missing or over 1024 characters (%d)" % (name, len(d)))


def files_of(name):
    base = os.path.join(SKILLS, name)
    for dirpath, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fn in sorted(files):
            if fn.endswith(SKIP_EXT):
                continue
            full = os.path.join(dirpath, fn)
            yield full, os.path.join(name, os.path.relpath(full, base)).replace(os.sep, "/")


def write_zip(path, names):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in names:
            for full, arc in files_of(name):
                info = zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                with open(full, "rb") as f:
                    data = f.read()
                if arc.endswith((".md", ".json", ".py", ".txt")):
                    data = data.replace(b"\r\n", b"\n")
                z.writestr(info, data)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "dist"))
    a = ap.parse_args(argv)
    names = sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))
    for n in names:
        validate(n)
    os.makedirs(a.out, exist_ok=True)
    for n in names:
        write_zip(os.path.join(a.out, n + ".zip"), [n])
    write_zip(os.path.join(a.out, "inkhook-all.zip"), names)
    print("wrote %d skill zips and inkhook-all.zip to %s" % (len(names), a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
