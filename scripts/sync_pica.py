#!/usr/bin/env python3
"""Backwards-compatible entry point syncing Casks/pica.rb via sync_casks.py."""

from __future__ import annotations

import os
import sys

import sync_casks


def main() -> int:
    argv = ["--app", "pica"]
    tag = os.environ.get("TARGET_TAG", "").strip()
    if tag:
        argv.extend(["--tag", tag])
    return sync_casks.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
