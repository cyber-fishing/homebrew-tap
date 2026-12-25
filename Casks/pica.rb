cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "1.1.0"
  sha256 arm:   "91d5c23eba5e41421ffcd6a0d17c8a888e727f36871515834aa5af1c78535344",
         intel: "d6398f0cb3e409e1fc37dba8e733f2216bfb6719e9d354d666c743ad3db6aa3b"

  url "https://github.com/cyber-fishing/pica/releases/download/v#{version}/Pica-#{version}-#{arch}.dmg"
  name "Pica"
  desc "Local-first native GPU Markdown knowledge workbench & AI Agent CLI control plane"
  homepage "https://cyber-fishing.github.io/pica/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: :monterey

  app "Pica.app"
  binary "#{appdir}/Pica.app/Contents/MacOS/pica"

  postflight_steps do
    # Pica macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    run "/usr/bin/xattr",
        args:         ["-dr", "com.apple.quarantine", "{{appdir}}/Pica.app"],
        must_succeed: false
  end

  uninstall quit: "io.github.cyber-fishing.pica"

  zap trash: [
    "~/Library/Application Support/Pica",
    "~/Library/Caches/Pica",
    "~/Library/Preferences/io.github.cyber-fishing.pica.plist",
  ]
end
