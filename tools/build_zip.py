#!/usr/bin/env python3
"""Rebuild brand-naming.zip from the brand-naming/ folder, or check that it is up to date.

  python3 tools/build_zip.py           # rebuild the zip
  python3 tools/build_zip.py --check   # exit 1 if the zip doesn't match the folder

The zip holds what Claude needs to run the skill. Test cases (evals/) and caches stay out of
it. Entries are sorted and carry a fixed timestamp, so the same files always give the same
zip and git shows a change only when the skill changed.
"""

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "brand-naming"
ZIP = ROOT / "brand-naming.zip"
SKIP_DIRS = {"evals", "__pycache__"}
SKIP_FILES = {".DS_Store"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def skill_files():
    """Map of archive name -> file path for everything that ships."""
    files = {}
    for path in sorted(SKILL.rglob("*")):
        rel = path.relative_to(SKILL)
        if not path.is_file() or path.name in SKIP_FILES or path.suffix == ".pyc":
            continue
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        files[f"{SKILL.name}/{rel.as_posix()}"] = path
    return files


def build():
    files = skill_files()
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, path in files.items():
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            mode = 0o755 if path.suffix in (".py", ".sh") else 0o644
            info.external_attr = mode << 16
            zf.writestr(info, path.read_bytes())
    print(f"Wrote {ZIP.name}: {len(files)} files")


def check():
    files = skill_files()
    if not ZIP.exists():
        print(f"{ZIP.name} is missing. Run: python3 tools/build_zip.py")
        return 1
    problems = []
    with zipfile.ZipFile(ZIP) as zf:
        zipped = {i.filename: zf.read(i) for i in zf.infolist() if not i.is_dir()}
    for name, path in files.items():
        if name not in zipped:
            problems.append(f"missing from zip: {name}")
        elif zipped[name] != path.read_bytes():
            problems.append(f"out of date in zip: {name}")
    problems += [f"in zip but not in folder: {n}" for n in zipped if n not in files]
    if problems:
        print(f"{ZIP.name} does not match {SKILL.name}/:")
        print("\n".join("  " + p for p in problems))
        print("Run: python3 tools/build_zip.py")
        return 1
    print(f"{ZIP.name} matches {SKILL.name}/ ({len(files)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv[1:] else build())
