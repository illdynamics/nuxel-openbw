"""Build an explicit, fresh CI upload set. Run from the checkout root."""
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def check():
    version = subprocess.check_output(["src/nuxel-openbw", "--version"], text=True).strip()
    require(version == Path("VERSION").read_text().strip(), "launcher version drift")
    spec = Path("packaging/rpm/nuxel-openbw.spec").read_text()
    require(re.findall(r"^Version:\s+(\S+)", spec, re.M) == ["%{app_version}"], "spec drift")
    revision = re.search(r"^Release:\s+([0-9]+)$", spec, re.M).group(1)
    require(f"badge/version-{version}-" in Path("README.md").read_text(), "README drift")
    require(f"## v{version} " in Path("CHANGELOG.md").read_text(), "missing changelog")
    return version, revision


def bundle(version, revision, source, out, env):
    sha = env["SOURCE_SHA"]
    require(re.fullmatch("[0-9a-f]{40}", sha), "invalid commit")
    name = f"nuxel-openbw-{version}-{revision}.noarch.rpm"
    require(list(source.glob("*.rpm")) == [source / name], "unexpected RPM inventory")
    digest = hashlib.sha256((source / name).read_bytes()).hexdigest()
    require((source / "SHA256SUMS").read_text() == f"{digest}  {name}\n", "checksum mismatch")
    out.mkdir()
    for path in (source / name, source / "SHA256SUMS", Path("VERSION"),
                 Path("docs/starcraftageddon/installation.md")):
        shutil.copyfile(path, out / path.name)
    info = dict(version=version, rpm_release=revision, package_architecture="noarch",
                source_commit=sha, repository=env["GITHUB_REPOSITORY"],
                run_id=env["GITHUB_RUN_ID"], build_architecture=platform.machine(),
                build_environment=platform.freedesktop_os_release()["PRETTY_NAME"],
                package_filename=name, package_sha256=digest)
    (out / "BUILD-INFO.json").write_text(json.dumps(info, indent=2) + "\n")


if __name__ == "__main__":
    version, revision = check()
    if sys.argv[1:] == ["bundle"]:
        bundle(version, revision, Path("dist"), Path("upload-rpm"), os.environ)
    else:
        require(sys.argv[1:] == ["check"], "expected check or bundle")
