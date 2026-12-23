cask "sakana" do
  version "0.11.0"
  sha256 "fc1320fec02cf8f7bafa7df8b0d59c26c865b4755cac67bc6219dc10b4538fb6"

  url "https://github.com/cyber-fishing/sakana/releases/download/v#{version}/sakana-v#{version}-macos-arm64.dmg"
  name "sakana"
  desc "Lightweight native GPU launcher, clipboard manager, and bookmarks hub for macOS"
  homepage "https://github.com/cyber-fishing/sakana"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "sakana.app"

  postflight_steps do
    # sakana macOS builds currently use local ad-hoc signing (not Apple notarized).
    # Clear quarantine only after Homebrew verifies the pinned SHA-256 above.
    run "/usr/bin/xattr",
        args:         ["-dr", "com.apple.quarantine", "{{appdir}}/sakana.app"],
        must_succeed: false
  end

  uninstall quit: "com.cyber-fishing.sakana"

  zap trash: [
    "~/Library/Application Support/sakana",
    "~/Library/Caches/com.cyber-fishing.sakana",
    "~/Library/Preferences/com.cyber-fishing.sakana.plist",
  ]
end
