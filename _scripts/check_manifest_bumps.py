#!/usr/bin/env python3
"""Verify every changed package bumped its _manifest.yml version.

Compares the working tree (committed + uncommitted) against a base ref
(default: origin/main). For each top-level package directory that has any
changed file, `_manifest.yml` must exist and its `version` must be strictly
greater than the base version (new packages are exempt from the comparison).

Exits non-zero if any package changed without a version bump.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

VERSION_RE = re.compile(r"^version:\s*[\"']?(\d+)\.(\d+)\.(\d+)[\"']?\s*$", re.M)


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    return r.returncode, r.stdout


def parse(text):
    m = VERSION_RE.search(text or "")
    return tuple(int(x) for x in m.groups()) if m else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="origin/main", help="base ref to compare against")
    args = ap.parse_args()

    rc, base = git("merge-base", args.base, "HEAD")
    if rc:
        print(f"ERROR: cannot resolve base ref '{args.base}' (try: git fetch origin main)")
        return 2
    base = base.strip()
    _, changed = git("diff", "--name-only", base)
    _, untracked = git("ls-files", "--others", "--exclude-standard")

    packages = set()
    for path in (changed + untracked).splitlines():
        top = path.split("/", 1)[0]
        if "/" in path and not top.startswith((".", "_")) and Path(top, "package.yml").exists():
            packages.add(top)

    bad = []
    for pkg in sorted(packages):
        manifest = Path(pkg, "_manifest.yml")
        new = parse(manifest.read_text()) if manifest.exists() else None
        _, old_text = git("show", f"{base}:{pkg}/_manifest.yml")
        old = parse(old_text)
        if new is None:
            print(f"FAIL  {pkg}: missing or unreadable _manifest.yml version")
            bad.append(pkg)
        elif old is None:
            print(f"OK    {pkg}: new package ({'.'.join(map(str, new))})")
        elif new > old:
            print(f"OK    {pkg}: {'.'.join(map(str, old))} -> {'.'.join(map(str, new))}")
        else:
            print(f"FAIL  {pkg}: changed but version not bumped ({'.'.join(map(str, old))})")
            bad.append(pkg)

    if bad:
        print("\nBump `version` in each failing _manifest.yml (see AGENTS.md versioning rule).")
        return 1
    print(f"SUCCESS: {len(packages)} changed package(s) bumped correctly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
