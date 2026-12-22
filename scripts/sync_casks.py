#!/usr/bin/env python3
"""Sync Homebrew Casks (pica, retty, sakana) from cyber-fishing GitHub Releases."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import urllib.request

TAG_RE = re.compile(r"^v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}$")
SHA_LINE_RE = re.compile(r"^([0-9a-f]{64})  (\S+)$")
APPS = ("pica", "retty", "sakana")


def fetch(url: str, headers: dict[str, str]) -> bytes:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def parse_sha_for_asset(text: str, expected_name: str, source: str) -> str:
    for line in text.strip().splitlines():
        m = SHA_LINE_RE.match(line.strip())
        if m and m.group(2) == expected_name:
            return m.group(1)
    raise ValueError(f"missing or invalid SHA-256 entry for {expected_name!r} in {source}")


def render_pica_cask(version: str, sha_arm64: str, sha_x86_64: str) -> str:
    return f'''cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "{version}"
  sha256 arm:   "{sha_arm64}",
         intel: "{sha_x86_64}"

  url "https://github.com/cyber-fishing/pica/releases/download/v#{{version}}/Pica-#{{version}}-#{{arch}}.dmg"
  name "Pica"
  desc "Local-first native GPU Markdown knowledge workbench & AI Agent CLI control plane"
  homepage "https://cyber-fishing.github.io/pica/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: :monterey

  app "Pica.app"
  binary "#{{appdir}}/Pica.app/Contents/MacOS/pica"

  postflight_steps do
    # Pica macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    run "/usr/bin/xattr",
        args:         ["-dr", "com.apple.quarantine", "{{{{appdir}}}}/Pica.app"],
        must_succeed: false
  end

  uninstall quit: "io.github.cyber-fishing.pica"

  zap trash: [
    "~/Library/Application Support/Pica",
    "~/Library/Caches/Pica",
    "~/Library/Preferences/io.github.cyber-fishing.pica.plist",
  ]
end
'''


def render_retty_cask(version: str, sha_arm64: str, sha_x86_64: str) -> str:
    return f'''cask "retty" do
  arch arm: "arm64", intel: "x86_64"

  version "{version}"
  sha256 arm:   "{sha_arm64}",
         intel: "{sha_x86_64}"

  url "https://github.com/cyber-fishing/retty/releases/download/v#{{version}}/Retty-#{{version}}-#{{arch}}.dmg"
  name "Retty"
  desc "Native SSH terminal workspace with zero-config static daemon, persistent sessions, and Agent Scratchpad"
  homepage "https://cyber-fishing.github.io/retty/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: :monterey

  app "Retty.app"
  binary "#{{appdir}}/Retty.app/Contents/MacOS/retty"

  postflight_steps do
    # Retty macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    run "/usr/bin/xattr",
        args:         ["-dr", "com.apple.quarantine", "{{{{appdir}}}}/Retty.app"],
        must_succeed: false
  end

  uninstall quit: "dev.retty.desktop"

  zap trash: [
    "~/.config/retty",
    "~/Library/Preferences/dev.retty.desktop.plist",
  ]
end
'''


def render_sakana_cask(version: str, sha_arm64: str) -> str:
    return f'''cask "sakana" do
  version "{version}"
  sha256 "{sha_arm64}"

  url "https://github.com/cyber-fishing/sakana/releases/download/v#{{version}}/sakana-v#{{version}}-macos-arm64.dmg"
  name "sakana"
  desc "Lightweight native GPU launcher, clipboard manager, and bookmarks hub for macOS"
  homepage "https://github.com/cyber-fishing/sakana"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "sakana.app"

  postflight_steps do
    # sakana macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    run "/usr/bin/xattr",
        args:         ["-dr", "com.apple.quarantine", "{{{{appdir}}}}/sakana.app"],
        must_succeed: false
  end

  uninstall quit: "com.cyber-fishing.sakana"

  zap trash: [
    "~/Library/Application Support/sakana",
    "~/Library/Caches/com.cyber-fishing.sakana",
    "~/Library/Preferences/com.cyber-fishing.sakana.plist",
  ]
end
'''


def api_headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "cyber-fishing-homebrew-tap-sync",
    }
    token = os.environ.get("GH_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_release(repo: str, target_tag: str, headers: dict[str, str]) -> dict:
    if target_tag:
        if not TAG_RE.match(target_tag):
            raise ValueError(f"invalid tag input: {target_tag!r}")
        url = f"https://api.github.com/repos/{repo}/releases/tags/{target_tag}"
    else:
        url = f"https://api.github.com/repos/{repo}/releases/latest"
    return json.loads(fetch(url, headers))


def sync_app(app: str, target_tag: str, repo_root: pathlib.Path, headers: dict[str, str]) -> bool:
    repo = f"cyber-fishing/{app}"
    release = fetch_release(repo, target_tag, headers)
    if release.get("draft") or release.get("prerelease"):
        print(f"[{app}] Release is draft/prerelease; skipping.")
        return False

    tag = release["tag_name"]
    if not TAG_RE.match(tag):
        raise ValueError(f"[{app}] unexpected release tag: {tag!r}")
    version = tag[1:]
    assets = {a["name"]: a["browser_download_url"] for a in release.get("assets", [])}

    if app in ("pica", "retty"):
        title = "Pica" if app == "pica" else "Retty"
        arm_dmg = f"{title}-{version}-arm64.dmg"
        x64_dmg = f"{title}-{version}-x86_64.dmg"
        arm_sidecar = f"{arm_dmg}.sha256"
        x64_sidecar = f"{x64_dmg}.sha256"
        if arm_sidecar not in assets or x64_sidecar not in assets:
            print(f"[{app}] Release {tag} missing macOS SHA-256 sidecars; skipping.")
            return False
        sha_arm = parse_sha_for_asset(
            fetch(assets[arm_sidecar], headers).decode("ascii"), arm_dmg, arm_sidecar
        )
        sha_x64 = parse_sha_for_asset(
            fetch(assets[x64_sidecar], headers).decode("ascii"), x64_dmg, x64_sidecar
        )
        rendered = (
            render_pica_cask(version, sha_arm, sha_x64)
            if app == "pica"
            else render_retty_cask(version, sha_arm, sha_x64)
        )
    elif app == "sakana":
        dmg = f"sakana-v{version}-macos-arm64.dmg"
        if dmg not in assets or "SHA256SUMS.txt" not in assets:
            print(f"[{app}] Release {tag} missing {dmg} or SHA256SUMS.txt; skipping.")
            return False
        sums = fetch(assets["SHA256SUMS.txt"], headers).decode("ascii")
        sha_arm = parse_sha_for_asset(sums, dmg, "SHA256SUMS.txt")
        rendered = render_sakana_cask(version, sha_arm)
    else:
        raise ValueError(f"unsupported app: {app!r}")

    out = repo_root / "Casks" / f"{app}.rb"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(rendered, encoding="utf-8")
    print(f"[{app}] Rendered {out} for {tag}")
    return True


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--app",
        choices=("all", *APPS),
        default=os.environ.get("TARGET_APP", "all").strip() or "all",
    )
    parser.add_argument(
        "--tag",
        default=os.environ.get("TARGET_TAG", "").strip(),
        help="Optional release tag (only valid when --app selects a single app)",
    )
    args = parser.parse_args(argv)

    if args.tag and args.app == "all":
        print("error: --tag requires a specific --app (pica, retty, or sakana)", file=sys.stderr)
        return 2

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    headers = api_headers()
    targets = APPS if args.app == "all" else (args.app,)
    for app in targets:
        sync_app(app, args.tag, repo_root, headers)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
