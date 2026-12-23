cask "retty" do
  arch arm: "arm64", intel: "x86_64"

  version "1.6.1"
  sha256 arm:   "9efe15f1d91c80670c8404dcc475bbb3e3bdf58bd1d83ac025b18b3578756b09",
         intel: "e6d681a51b3ad8f4dd4ad7e2bef83012926edfba67bc4b6f524e3e6bc900bb58"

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
