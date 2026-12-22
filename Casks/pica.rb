cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "1.0.5"
  sha256 arm:   "f783326c5dd7d5ffd6de8909821cf800d0a056136406122a7325e3b0ea44b6d2",
         intel: "40dd6d6d6b6b8539982eafe16b2640db5d5ba14e064fbcee43f25f6c900ff04f"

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
