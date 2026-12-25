# Homebrew Tap for isitlive

Official Homebrew Cask tap for macOS desktop apps from `isitlive`:

- **[Pica](https://isitlive.github.io/pica/)** — Local-first native GPU Markdown knowledge workbench & AI Agent CLI control plane
- **[Retty](https://isitlive.github.io/retty/)** — Native SSH terminal workspace with zero-config static daemon, persistent sessions, and Agent Scratchpad
- **[sakana](https://github.com/isitlive/sakana)** — Lightweight native GPU launcher, clipboard manager, and bookmarks hub for macOS (Apple Silicon)

## Install (macOS)

```bash
brew install --cask isitlive/tap/pica
brew install --cask isitlive/tap/retty
brew install --cask isitlive/tap/sakana
```

Pica and Retty also link their CLI binaries (`pica` / `retty`) onto your `PATH`.

## Upgrade

All casks declare `uninstall quit:` for their real macOS bundle IDs, so Homebrew cleanly quits the running app before replacing it and reopens the new version automatically:

```bash
brew upgrade --cask pica retty sakana
```

> If you installed Pica or Retty before `uninstall quit:` was added, run `brew reinstall --cask pica retty` once to refresh Homebrew's local installed metadata; every subsequent `brew upgrade` will auto-quit and reopen cleanly.

## Uninstall

```bash
brew uninstall --cask pica
brew uninstall --cask retty
brew uninstall --cask sakana
```
