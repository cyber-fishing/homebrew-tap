cask "pica" do
  arch arm: "arm64", intel: "x86_64"

  version "1.2.0"
  sha256 arm:   "757980da4ae6c33898f1abce04ea6e1c339e71015406758ec0a045754de86a5a",
         intel: "9ceb8bee26060653d22089279188a0d1f15f3ae09e1d35f1c506705a2f575f08"

  url "https://github.com/isitlive/pica/releases/download/v#{version}/Pica-#{version}-#{arch}.dmg"
  name "Pica"
  desc "Local-first native GPU Markdown knowledge workbench & AI Agent CLI control plane"
  homepage "https://isitlive.github.io/pica/"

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

  uninstall quit: "io.github.isitlive.pica"

  zap trash: [
    "~/Library/Application Support/Pica",
    "~/Library/Caches/Pica",
    "~/Library/Preferences/io.github.isitlive.pica.plist",
  ]
end
