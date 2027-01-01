import hashlib
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import Mock

host = runpy.run_path("src/nuxel-openbw")
release = runpy.run_path("packaging/rpm/artifact.py")


class Release(unittest.TestCase):
    def test_bad_version(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "VERSION"
            for value in ("", "01.2.3", "1.2", "v1.0.0", "1.0.0\n%prep", "1.2.3 ", "1.0.0-rc"):
                path.write_text(value)
                with self.assertRaises(ValueError):
                    host["version_from"](path)

    def test_bundle(self):
        version, revision = release["check"]()
        with tempfile.TemporaryDirectory() as work:
            src = Path(work)
            out = src / "out"
            rpm = src / f"nuxel-openbw-{version}-{revision}.noarch.rpm"
            rpm.write_bytes(b"fixture")
            sha = hashlib.sha256(rpm.read_bytes()).hexdigest()
            env = dict(SOURCE_SHA="a"*40, GITHUB_REPOSITORY="test/repo", GITHUB_RUN_ID="42")
            args = (version, revision, src, out, env)
            sums = src / "SHA256SUMS"
            sums.write_text("invalid")
            with self.assertRaises(ValueError):
                release["bundle"](*args)
            sums.write_text(f"{sha}  {rpm.name}\n")
            stale = src / "old.rpm"
            stale.touch()
            with self.assertRaises(ValueError):
                release["bundle"](*args)
            stale.unlink()
            release["bundle"](*args)
            info = json.loads((out / "BUILD-INFO.json").read_text())
            self.assertEqual(info["package_sha256"], sha)
            self.assertEqual(info["source_commit"], env["SOURCE_SHA"])
            self.assertEqual(info["version"], version)
            self.assertEqual({p.name for p in out.iterdir()}, {
                "BUILD-INFO.json", "VERSION", "SHA256SUMS", "installation.md", rpm.name})

    def test_no_unapproved_download(self):
        download = Mock()
        host["cancel_download"](None, download)
        download.cancel.assert_called_once_with()
        download.set_destination.assert_not_called()
