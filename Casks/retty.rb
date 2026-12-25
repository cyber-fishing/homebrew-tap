cask "retty" do
  arch arm: "arm64", intel: "x86_64"

  version "1.7.2"
  sha256 arm:   "ea98b0cc5c0aec14658146de2d4f7c146ffeec8bc04717e4a4377b832421ad4a",
         intel: "5b5155c25cd698623f4411a0ac67931ff5de5c025c81a60e860bca395730bb83"

  url "https://github.com/isitlive/retty/releases/download/v#{version}/Retty-#{version}-#{arch}.dmg"
  name "Retty"
  desc "Native SSH terminal workspace with zero-config static daemon, persistent sessions, and Agent Scratchpad"
  homepage "https://isitlive.github.io/retty/"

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
