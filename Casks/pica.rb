cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "1.0.4"
  sha256 arm:   "7091fe6d875f47cbf35fd05b3de05124b2ca4be45ce4ec25732bd7522a7c3b76",
         intel: "546a844c4fe6631a18dbb7c79fb9fdb75628bc1e435cfb625c00e1f567e035c9"

  url "https://github.com/cyber-fishing/pica/releases/download/v#{version}/Pica-#{version}-#{arch}.dmg",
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
  binary "#{appdir}/Pica.app/Contents/MacOS/pica"

  postflight do
    # Pica macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    system_command "/usr/bin/xattr",
                   args: ["-dr", "com.apple.quarantine", "#{appdir}/Pica.app"],
                   sudo: false,
                   must_succeed: false
  end

  zap trash: [
    "~/Library/Application Support/Pica",
    "~/Library/Caches/Pica",
    "~/Library/Preferences/dev.pica.desktop.plist",
  ]
end
