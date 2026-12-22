cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "1.0.8"
  sha256 arm:   "4d2631e545337bcde4754d38cfe7c2a596a4ac56d3aff4afbcaab6883770f8b3",
         intel: "2d48087244f4d239d7134da2bc726a2aa613613f5046a7032d182c0af6f7bfaa"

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
