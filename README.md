# Homebrew Tap for cyber-fishing

Official Homebrew Cask tap for desktop apps from `cyber-fishing`:

- **[Pica](https://cyber-fishing.github.io/pica/)** — Local-first native GPU Markdown knowledge workbench & AI Agent CLI control plane
- **[Retty](https://cyber-fishing.github.io/retty/)** — Native SSH terminal workspace with zero-config static daemon, persistent sessions, and Agent Scratchpad

## Install (macOS)

```bash
# Pica
brew install --cask cyber-fishing/tap/pica

# Retty
brew install --cask cyber-fishing/tap/retty
```

Each cask installs the `.app` bundle into `/Applications` and links its CLI binary (`pica` / `retty`) onto your `PATH`.

## Upgrade

```bash
brew upgrade --cask pica
brew upgrade --cask retty
```

## Uninstall

```bash
brew uninstall --cask pica
brew uninstall --cask retty
```
