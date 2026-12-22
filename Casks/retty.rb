cask "retty" do
  arch arm: "arm64", intel: "x86_64"

  version "1.4.0"
  sha256 arm:   "8518446088efc41875d7288075c15138d84ee04a3d6410ecf5e9a3a98bc40c5e",
         intel: "f961c226377adeb8a461b6069acad7ae9e451ec7884fae2b9512e31b97b2a21f"

  url "https://github.com/cyber-fishing/retty/releases/download/v#{version}/Retty-#{version}-#{arch}.dmg",
      verified: "github.com/cyber-fishing/retty/"
  name "Retty"
  desc "Native SSH terminal workspace with zero-config static daemon, persistent sessions, and Agent Scratchpad"
  homepage "https://cyber-fishing.github.io/retty/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: ">= :monterey"

  app "Retty.app"
  binary "#{appdir}/Retty.app/Contents/MacOS/retty"

  postflight do
    # Retty macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    system_command "/usr/bin/xattr",
                   args: ["-dr", "com.apple.quarantine", "#{appdir}/Retty.app"],
                   sudo: false,
                   must_succeed: false
  end

  zap trash: [
    "~/.config/retty",
    "~/Library/Preferences/dev.retty.desktop.plist",
  ]
end
