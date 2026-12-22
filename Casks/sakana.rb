cask "sakana" do
  version "0.10.1"
  sha256 "6519c3863cf8c1e29ef884ae8522898aceb4fed0cd0ae415c104f72533ce7260"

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
