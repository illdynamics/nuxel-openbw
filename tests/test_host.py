import configparser
import contextlib
import io
import json
import os
from pathlib import Path
import runpy
import socket
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src/nuxel-openbw"
host = runpy.run_path(str(SCRIPT))["main"].__globals__
ID = "dev.nuxel.OpenBWWeb"


class Host(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        env = patch.dict(os.environ, {"HOME": work.name, "PATH": os.defpath}, clear=True)
        env.start()
        self.addCleanup(env.stop)
        self.dirs = host["paths"]()

    def cli(self, *args):
        return subprocess.run([SCRIPT, *args], text=True, capture_output=True, timeout=15)

    def invoke(self):
        with contextlib.redirect_stderr(io.StringIO()):
            return host["main"]([])

    def test_identity(self):
        self.assertEqual(host["APP_ID"], ID)
        self.assertEqual(host["ORIGIN"], "https://openbw.heiner.ai/")

    def test_desktop(self):
        desktop = ROOT / "data" / (ID + ".desktop")
        subprocess.run(["desktop-file-validate", desktop], check=True)
        cp = configparser.ConfigParser()
        cp.read(desktop)
        self.assertEqual(cp["Desktop Entry"]["Exec"], "nuxel-openbw")
        self.assertEqual(cp["Desktop Entry"]["Icon"], ID)
        self.assertEqual(cp["Desktop Entry"]["StartupWMClass"], ID)

    def test_version(self):
        self.assertEqual(self.cli("--version").stdout.strip(), host["VERSION"])

    def test_no_url_override(self):
        os.environ["NUXEL_BROWSER_URL"] = "https://other.invalid"
        self.assertEqual(self.cli("https://other.invalid").returncode, 2)
        self.assertEqual(self.cli("--url", "file:///etc").returncode, 2)
        self.assertEqual(runpy.run_path(str(SCRIPT))["ORIGIN"], "https://openbw.heiner.ai/")

    def test_argument_conflicts(self):
        for args in [("--fullscreen", "--windowed"), ("--diag",), ("--no-sandbox",)]:
            self.assertEqual(self.cli(*args).returncode, 2)

    def test_launch_modes(self):
        for flag in ("windowed", "maximized", "fullscreen"):
            with patch.dict(host, launch=lambda mode: mode):
                self.assertEqual(host["main"](["--" + flag]), flag)

    def test_same_origin(self):
        for uri in ("https://openbw.heiner.ai/a?q=1", "https://OPENBW.heiner.ai:443/#x"):
            self.assertEqual(host["navigation"](uri), "allow")

    def test_external_needs_gesture(self):
        self.assertEqual(host["navigation"]("https://other.invalid"), "deny")
        self.assertEqual(host["navigation"]("https://other.invalid", True), "confirm")

    def test_bad_uris(self):
        for uri in ("http://openbw.heiner.ai", "https://openbw.heiner.ai.evil",
                    "https://openbw.heiner.ai@evil", "https://[bad", "javascript:void(0)",
                    "file:///etc", "data:text/html,test", "https://openbw.heiner.ai:444",
                    "https://openbw.heiner.ai\\@evil", "https://openbw.heiner.ai\n", None):
            self.assertEqual(host["navigation"](uri), "deny", uri)

    def test_xdg_defaults(self):
        self.assertEqual(self.dirs["data"], self.root / ".local/share" / ID)
        self.assertEqual(self.dirs["config"], self.root / ".config" / ID)
        self.assertEqual(self.dirs["cache"], self.root / ".cache" / ID)

    def test_xdg_absolute(self):
        os.environ["XDG_DATA_HOME"] = str(self.root / "a b")
        self.assertEqual(host["paths"]()["data"], self.root / "a b" / ID)

    def test_relative_xdg_ignored(self):
        os.environ["XDG_CACHE_HOME"] = "junk"
        self.assertEqual(host["paths"](), self.dirs)

    def test_lock_reuse(self):
        marker = self.dirs["data"] / "sentinel"
        for run in range(2):
            fd = host["acquire"](self.dirs)
            try:
                if run:
                    self.assertEqual(marker.read_text(), "kept")
                marker.write_text("kept")
            finally:
                os.close(fd)

    def test_concurrent(self):
        fd = host["acquire"](self.dirs)
        self.addCleanup(os.close, fd)
        with self.assertRaises(BlockingIOError):
            host["acquire"](self.dirs)

    def test_crash_releases_lock(self):
        proc = subprocess.run(["python3", "-c",
            "import runpy, os; h=runpy.run_path('src/nuxel-openbw');"
            "h['acquire'](h['paths']()); os._exit(5)"], cwd=ROOT)
        self.assertEqual(proc.returncode, 5)
        os.close(host["acquire"](self.dirs))

    def test_modes(self):
        for directory in self.dirs.values():
            directory.mkdir(parents=True)
            directory.chmod(0o755)
        os.close(host["acquire"](self.dirs))
        for d in self.dirs.values():
            self.assertEqual(d.stat().st_mode & 0o777, 0o700)

    def test_profile_symlink(self):
        target = self.root / "ordinary"
        target.mkdir()
        mode = target.stat().st_mode
        self.dirs["data"].parent.mkdir(parents=True)
        self.dirs["data"].symlink_to(target)
        with self.assertRaises(OSError):
            host["acquire"](self.dirs)
        self.assertEqual(mode, target.stat().st_mode)

    def test_root_refused(self):
        with patch("os.geteuid", return_value=0):
            with self.assertRaisesRegex(RuntimeError, "session user"):
                host["launch"]("windowed")

    def test_missing_wayland(self):
        with patch("os.geteuid", return_value=1000):
            self.assertFalse(host["wayland"]())
            self.assertEqual(self.invoke(), 1)
            self.assertFalse(self.dirs["data"].exists())

    def test_wayland_socket(self):
        os.environ["XDG_RUNTIME_DIR"] = str(self.root)
        try:
            sock = socket.socket(socket.AF_UNIX)
        except PermissionError:
            self.skipTest("AF_UNIX disabled by host policy")
        with sock:
            sock.bind(str(self.root / "wayland-0"))
            self.assertTrue(host["wayland"]())

    def test_missing_webkit(self):
        def missing():
            raise ImportError
        with patch("os.geteuid", return_value=1000), patch.dict(
                host, wayland=lambda: True, toolkit=missing, graphics=lambda: {}):
            self.assertEqual(self.invoke(), 1)

    def test_graphics_helper(self):
        helper = self.root / "profile"
        helper.write_text("#!/bin/sh\ntest \"$*\" = 'env webkit' || exit 1\n"
                          "echo 'export NUXEL_GRAPHICS_PROFILE_ACTIVE=fully-accelerated'\n"
                          "echo 'export LD_PRELOAD=evil'\n"
                          "echo 'export WEBKIT_DMABUF_RENDERER_DISABLE_GBM=1'\n")
        helper.chmod(0o700)
        with patch.dict(host, PROFILE=helper):
            env = host["graphics"]()
            self.assertEqual(env["GDK_GL"], "gles,always")
            self.assertEqual(env["WEBKIT_DMABUF_RENDERER_DISABLE_GBM"], "1")
            self.assertNotIn("LD_PRELOAD", env)

    def test_failed_helper(self):
        with patch.dict(host, PROFILE=Path("/bin/false")):
            with self.assertRaises(RuntimeError):
                host["graphics"]()

    def test_software_override(self):
        os.environ.update(NUXEL_GRAPHICS_PROFILE_ACTIVE="fully-accelerated",
                          LIBGL_ALWAYS_SOFTWARE="1")
        self.assertNotIn("GDK_GL", host["graphics"]())
        self.assertTrue(host["software"](host["graphics"]()))

    def test_no_gpu(self):
        with patch.object(Path, "exists", return_value=False), patch.object(
                Path, "glob", return_value=iter(())):
            self.assertFalse(host["diagnostics"]()["capabilities"]["gpu_node"])

    def test_json(self):
        os.environ["NUXEL_GRAPHICS_PROFILE_ACTIVE"] = "private-marker"
        result = self.cli("--diagnostics")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("private-marker", result.stdout)
        data = json.loads(result.stdout)
        self.assertEqual(data["id"], ID)
        self.assertIsNone(data["live_process_tree"])
        self.assertFalse(self.dirs["data"].exists())

    def test_no_false_acceleration(self):
        os.environ["NUXEL_GRAPHICS_PROFILE_ACTIVE"] = "fully-accelerated"
        report = host["diagnostics"]()
        self.assertEqual(set(report["verification"].values()), {"UNKNOWN"})
        self.assertEqual(report["capabilities"]["wayland_dmabuf"], "UNKNOWN")

    def test_memfd_closed(self):
        before = len(os.listdir("/proc/self/fd"))
        for _ in range(5):
            self.assertIn(host["probe_memfd"](), ("UNKNOWN", "AVAILABLE"))
        self.assertEqual(len(os.listdir("/proc/self/fd")), before)

    def test_memfd_unavailable(self):
        with patch("os.memfd_create", side_effect=OSError):
            self.assertEqual(host["probe_memfd"](), "UNKNOWN")

    def test_vendor_proc(self):
        with subprocess.Popen(["sleep", "10"]) as child:
            try:
                self.assertIn(child.pid, host["parent_index"]()[os.getpid()])
                with patch.object(Path, "exists", return_value=False), patch(
                        "os.readlink", return_value="anon_inode:dmabuf_udmabuf"):
                    data = host["snapshot"](os.getpid())
                self.assertGreaterEqual(data["processes"], 2)
                self.assertEqual(data["dmabuf_fd"], "OBSERVED")
            finally:
                child.terminate()

    def test_sample(self):
        data = host["snapshot"](os.getpid())
        self.assertGreaterEqual(data["processes"], 1)
        self.assertGreater(data["rss_bytes_sum"], 0)

    def test_staged_transaction(self):
        dest = self.root / "stage"
        def make(target):
            subprocess.run(["make", target, "DESTDIR=" + str(dest)], cwd=ROOT, check=True,
                           stdout=subprocess.DEVNULL)
        make("install")
        installed = dest / "usr/bin/nuxel-openbw"
        self.assertTrue(os.access(installed, os.X_OK))
        self.assertEqual(subprocess.check_output([installed, "--version"], text=True).strip(),
                         host["VERSION"])
        self.assertEqual(installed.read_bytes(), SCRIPT.read_bytes())
        self.assertEqual({str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file()},
                         {"usr/bin/nuxel-openbw", "usr/share/nuxel-openbw/VERSION", f"usr/share/applications/{ID}.desktop",
                          f"usr/share/icons/hicolor/256x256/apps/{ID}.png"})
        os.close(host["acquire"](self.dirs))
        marker = self.dirs["data"] / "keep"
        marker.touch()
        installed.write_text("older version")
        make("install")
        self.assertEqual(installed.read_bytes(), SCRIPT.read_bytes())
        make("uninstall")
        self.assertFalse(any(p.is_file() for p in dest.rglob("*")))
        self.assertTrue(marker.exists())
