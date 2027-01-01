#!/usr/bin/python3 -I
"""Maintain only OpenBW's entry in the Nuxel Home bridge registry."""
import fcntl
import json
import os
from pathlib import Path
import stat
import sys
import tempfile

APP = "dev.nuxel.OpenBWWeb"
BINARY = "/usr/libexec/nuxel-openbw/home-launch"
ENTRY = dict(id=APP, name="OpenBW", type="native", url=APP + "://",
             category="games", status="installed", package="nuxel-openbw",
             native_binary=BINARY, install_source=BINARY, bridge_version="1",
             desktop_entry=APP + ".desktop", icon_origin="gtk",
             iconAsset="/assets/app-icons/dev.nuxel.OpenBWWeb.png",
             description="Isolated OpenBW Web launcher", docked=False,
             capabilities=["audio:playback"])


def update(path, remove):
    if not path.parent.exists():
        return
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        rewrite(path, remove)
    finally:
        os.close(directory)


def rewrite(path, remove):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("unsafe Home registry")
    doc = json.loads(path.read_bytes())
    if doc.get("schema") != "nuxel.app-registry/1" or not isinstance(doc.get("apps"), list):
        raise ValueError("unknown Home registry")
    apps = doc["apps"]
    for app in apps:
        if app.get("id") == APP and app.get("package") != ENTRY["package"]:
            raise ValueError("Home ID already owned")
    new = [app for app in apps if app.get("id") != APP]
    if not remove:
        new.append(ENTRY)
    if new == apps:
        return
    doc["apps"] = new
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".openbw-")
    try:
        with os.fdopen(fd, "w") as out:
            json.dump(doc, out, indent=2, ensure_ascii=False)
            out.write("\n")
            out.flush()
            os.fchown(fd, info.st_uid, info.st_gid)
            os.fchmod(fd, stat.S_IMODE(info.st_mode))
            os.fsync(fd)
        current = path.lstat()
        if (current.st_ino, current.st_ctime_ns) != (info.st_ino, info.st_ctime_ns):
            raise RuntimeError("Home registry changed during update")
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


if __name__ == "__main__":
    if sys.argv[1:] not in (["install"], ["remove"]):
        raise SystemExit(2)
    update(Path("/etc/nuxel/app-registry/app_registry.json"), sys.argv[1] == "remove")
