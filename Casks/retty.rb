cask "retty" do
  arch arm: "arm64", intel: "x86_64"

  version "1.7.0"
  sha256 arm:   "c48a18ca9ef2781bdca6c08c2c9b2662c3cac92f3d79bf2f510e1547a14ef653",
         intel: "c2d47a5aff1de88320bf90d1b606731ca2aa3a132ca49ecbcadf250435f46c9e"

  url "https://github.com/cyber-fishing/retty/releases/download/v#{version}/Retty-#{version}-#{arch}.dmg"
  name "Retty"
  desc "Native SSH terminal workspace with zero-config static daemon, persistent sessions, and Agent Scratchpad"
  homepage "https://cyber-fishing.github.io/retty/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: :monterey

  app "Retty.app"
  binary "#{appdir}/Retty.app/Contents/MacOS/retty"

  postflight_steps do
    # Retty macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    run "/usr/bin/xattr",
        args:         ["-dr", "com.apple.quarantine", "{{appdir}}/Retty.app"],
        must_succeed: false
  end

  uninstall quit: "dev.retty.desktop"

  zap trash: [
    "~/.config/retty",
    "~/Library/Preferences/dev.retty.desktop.plist",
  ]
end
