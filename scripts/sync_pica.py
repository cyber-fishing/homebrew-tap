#!/usr/bin/env python3
"""Sync Casks/pica.rb from the latest stable cyber-fishing/pica GitHub Release."""

from __future__ import annotations

import json
import os
import pathlib
import re
import sys
import urllib.request

TAG_RE = re.compile(r"^v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}$")
SHA_LINE_RE = re.compile(r"^([0-9a-f]{64})  (\S+)\n?$")


def fetch(url: str, headers: dict[str, str]) -> bytes:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def render_cask(version: str, sha_arm64: str, sha_x86_64: str) -> str:
    return f'''cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "{version}"
  sha256 arm:   "{sha_arm64}",
         intel: "{sha_x86_64}"

  url "https://github.com/cyber-fishing/pica/releases/download/v#{{version}}/Pica-#{{version}}-#{{arch}}.dmg",
      verified: "github.com/cyber-fishing/pica/"
  name "Pica"
  desc "Local-first native GPU Markdown knowledge workbench & AI Agent CLI control plane"
  homepage "https://cyber-fishing.github.io/pica/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: ">= :monterey"

  app "Pica.app"
  binary "#{{appdir}}/Pica.app/Contents/MacOS/pica"

  postflight do
    # Pica macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    system_command "/usr/bin/xattr",
                   args: ["-dr", "com.apple.quarantine", "#{{appdir}}/Pica.app"],
                   sudo: false,
                   must_succeed: false
  end

  zap trash: [
    "~/Library/Application Support/Pica",
    "~/Library/Caches/Pica",
    "~/Library/Preferences/dev.pica.desktop.plist",
  ]
end
'''


def main() -> int:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "cyber-fishing-homebrew-tap-sync",
    }
    token = os.environ.get("GH_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    target_tag = os.environ.get("TARGET_TAG", "").strip()
    if target_tag:
        if not TAG_RE.match(target_tag):
            print(f"invalid tag input: {target_tag!r}", file=sys.stderr)
            return 2
        release_url = (
            f"https://api.github.com/repos/cyber-fishing/pica/releases/tags/{target_tag}"
        )
    else:
        release_url = "https://api.github.com/repos/cyber-fishing/pica/releases/latest"

    release = json.loads(fetch(release_url, headers))
    if release.get("draft") or release.get("prerelease"):
        print("Release is draft/prerelease; skipping.")
        return 0

    tag = release["tag_name"]
    if not TAG_RE.match(tag):
        print(f"unexpected release tag: {tag!r}", file=sys.stderr)
        return 2
    version = tag[1:]

    assets = {a["name"]: a["browser_download_url"] for a in release.get("assets", [])}
    arm_dmg = f"Pica-{version}-arm64.dmg"
    x64_dmg = f"Pica-{version}-x86_64.dmg"
    arm_sidecar = f"{arm_dmg}.sha256"
    x64_sidecar = f"{x64_dmg}.sha256"
    if arm_sidecar not in assets or x64_sidecar not in assets:
        print(f"Release {tag} missing macOS SHA-256 sidecars; skipping.")
        return 0

    def read_sha(sidecar: str, expected_dmg: str) -> str:
        text = fetch(assets[sidecar], headers).decode("ascii")
        m = SHA_LINE_RE.match(text)
        if not m or m.group(2) != expected_dmg:
            raise ValueError(f"invalid SHA-256 sidecar {sidecar}: {text!r}")
        return m.group(1)

    sha_arm64 = read_sha(arm_sidecar, arm_dmg)
    sha_x86_64 = read_sha(x64_sidecar, x64_dmg)

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    out = repo_root / "Casks" / "pica.rb"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_cask(version, sha_arm64, sha_x86_64), encoding="utf-8")
    print(f"Rendered {out} for {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
