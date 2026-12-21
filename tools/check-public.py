#!/usr/bin/env python3
"""Fail if any private-only (QAL) or Mixamo asset leaks into the public build.

Run before every public publish:  python3 tools/check-public.py
Checks filenames present in the staging tree AND references inside
text files (index.html, README, scripts). Binary GLBs/textures of
the public characters are not scanned for names.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Private-only asset filenames / stems (Fantasy Races + Bestiary, QAL).
FORBIDDEN = [
    "CreatorElfMale", "CreatorElfFemale",
    "CreatorOrcMale", "CreatorOrcFemale",
    "CreatorImp", "CreatorPuglin",
    "tex-elf-", "tex-orc-", "tex-imp-", "tex-puglin-",
    "tex-fantasy-hair-", "MI_FantasyHair",
    "elf-male", "elf-female", "orc-male", "orc-female",
    "Fantasy Races", "Bestiary",
    # Mixamo bodies: no redistribution rights for the raw models.
    "Soldier.glb", "Xbot", "Michelle", "Mixamo", "mixamorig",
]
TEXT_SUFFIXES = {".html", ".md", ".py", ".js", ".json", ".txt"}

problems = []
for path in sorted(ROOT.rglob("*")):
    if ".git" in path.parts or not path.is_file():
        continue
    if path.resolve() == pathlib.Path(__file__).resolve():
        continue  # this guard lists the names it forbids
    if path.name in ("THIRD_PARTY_NOTICES.md", "LICENSE"):
        continue  # license docs name excluded packs to explain the split
    for needle in FORBIDDEN:
        if needle in path.name:
            problems.append(f"forbidden file present: {path.relative_to(ROOT)}")
    if path.suffix in TEXT_SUFFIXES:
        text = path.read_text(errors="ignore")
        for needle in FORBIDDEN:
            if needle in text:
                problems.append(
                    f"forbidden reference {needle!r} in {path.relative_to(ROOT)}")

if problems:
    print("PUBLIC BUILD CHECK FAILED")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print(f"PUBLIC BUILD CHECK PASSED: no private-only assets in {ROOT}")
