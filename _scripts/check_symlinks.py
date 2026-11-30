#!/usr/bin/env python3
"""Verify that git symlinks in this repo resolve to real directories.

On Windows, a checkout without symlink support (core.symlinks=false, or no
Developer Mode / admin rights) turns each symlink into a small text file that
contains the link target. Agents then silently miss the linked content.

Exits non-zero if any tracked symlink is not a working symlink.
"""

import os
import subprocess
import sys


def tracked_symlinks():
    out = subprocess.run(
        ["git", "ls-files", "-s"], capture_output=True, text=True, check=True
    ).stdout
    return [line.split("\t", 1)[1] for line in out.splitlines() if line.startswith("120000")]


def main():
    links = tracked_symlinks()
    bad = []
    for path in links:
        if os.path.islink(path) and os.path.isdir(path):
            print(f"OK    {path} -> {os.readlink(path)}")
        elif os.path.isfile(path):
            target = open(path, encoding="utf-8", errors="replace").read().strip()
            print(f"FAIL  {path} is a plain file containing '{target}' (symlink not created)")
            bad.append(path)
        else:
            print(f"FAIL  {path} is missing or its target does not exist")
            bad.append(path)
    if bad:
        print(
            "\nFix (Windows): enable Developer Mode, then run\n"
            "  git config core.symlinks true\n"
            "  git checkout HEAD -- <each failing path above>\n"
            "or re-clone with: git clone -c core.symlinks=true <url>"
        )
        return 1
    print(f"SUCCESS: {len(links)} symlink(s) verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
