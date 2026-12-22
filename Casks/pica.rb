cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "1.0.9"
  sha256 arm:   "3486bd5230fc43c78dec2e599fcefbebdd4d1df33ddd3fd064920328eb00a3fc",
         intel: "a4e0fbf47766e7114e1a30920cb1a23df1b2e5e1cf2b4ad476b2d758d3ea0fa5"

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
