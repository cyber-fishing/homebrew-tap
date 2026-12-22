"""Unit tests for scripts/sync_casks.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_casks  # noqa: E402


class SyncCasksTests(unittest.TestCase):
    def _assert_homebrew7_clean(self, rb: str) -> None:
        self.assertIn("postflight_steps do", rb)
        self.assertIn('run "/usr/bin/xattr"', rb)
        self.assertIn("must_succeed: false", rb)
        self.assertIn("strategy :github_latest", rb)
        self.assertNotIn("verified:", rb)
        self.assertNotIn('">= :', rb)
        self.assertNotIn("postflight do", rb)
        self.assertNotIn("system_command", rb)
        self.assertNotIn("auto_updates true", rb)

    def test_pica_cask(self) -> None:
        rb = sync_casks.render_pica_cask("1.0.7", "a" * 64, "b" * 64)
        self._assert_homebrew7_clean(rb)
        self.assertIn("depends_on macos: :monterey", rb)
        self.assertIn('uninstall quit: "io.github.cyber-fishing.pica"', rb)
        self.assertIn("~/Library/Preferences/io.github.cyber-fishing.pica.plist", rb)
        self.assertNotIn("dev.pica.desktop.plist", rb)

    def test_retty_cask(self) -> None:
        rb = sync_casks.render_retty_cask("1.4.0", "a" * 64, "b" * 64)
        self._assert_homebrew7_clean(rb)
        self.assertIn("depends_on macos: :monterey", rb)
        self.assertIn('uninstall quit: "dev.retty.desktop"', rb)
        self.assertIn("~/Library/Preferences/dev.retty.desktop.plist", rb)

    def test_sakana_cask(self) -> None:
        rb = sync_casks.render_sakana_cask("0.10.1", "c" * 64)
        self._assert_homebrew7_clean(rb)
        self.assertIn("depends_on arch: :arm64", rb)
        self.assertIn("depends_on macos: :ventura", rb)
        self.assertIn('app "sakana.app"', rb)
        self.assertIn('uninstall quit: "com.cyber-fishing.sakana"', rb)
        self.assertIn("~/Library/Preferences/com.cyber-fishing.sakana.plist", rb)

    def test_parse_sha_from_sums(self) -> None:
        sums = (
            f"{'1' * 64}  sakana-v0.10.1-macos-arm64.dmg\n"
            f"{'2' * 64}  sakana-v0.10.1-macos-arm64.app.zip\n"
        )
        self.assertEqual(
            sync_casks.parse_sha_for_asset(sums, "sakana-v0.10.1-macos-arm64.dmg", "SHA256SUMS.txt"),
            "1" * 64,
        )


if __name__ == "__main__":
    unittest.main()
