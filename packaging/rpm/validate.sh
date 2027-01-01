#!/usr/bin/env bash
# Run only in the disposable Fedora CI container.
set -euo pipefail
test "${CI:-}" = true
cd dist
version=$(cat ../VERSION)
revision=$(awk '$1 == "Release:" {print $2}' ../packaging/rpm/nuxel-openbw.spec)
test -f "nuxel-openbw-$version-$revision.noarch.rpm"
sha256sum -c SHA256SUMS
rpmfile=(./*.rpm)
test "${#rpmfile[@]}" = 1
test "$(rpm -qp --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}.rpm' "$rpmfile")" = "${rpmfile#./}"
rpm -qpR "$rpmfile"
rpm -qplv "$rpmfile"
rpm -qp --qf '[%{FILEUSERNAME}:%{FILEGROUPNAME} %{FILEMODES:perms} %{FILENAMES}\n]' "$rpmfile" > manifest.txt
diff -u - manifest.txt <<'MANIFEST'
root:root -rwxr-xr-x /usr/bin/nuxel-openbw
root:root -rw-r--r-- /usr/share/applications/dev.nuxel.OpenBWWeb.desktop
root:root drwxr-xr-x /usr/share/doc/nuxel-openbw
root:root -rw-r--r-- /usr/share/doc/nuxel-openbw/THIRD_PARTY_NOTICES.md
root:root -rw-r--r-- /usr/share/doc/nuxel-openbw/installation.md
root:root -rw-r--r-- /usr/share/icons/hicolor/256x256/apps/dev.nuxel.OpenBWWeb.png
root:root drwxr-xr-x /usr/share/licenses/nuxel-openbw
root:root -rw-r--r-- /usr/share/licenses/nuxel-openbw/LICENSE
root:root drwxr-xr-x /usr/share/nuxel-openbw
root:root -rw-r--r-- /usr/share/nuxel-openbw/VERSION
MANIFEST
export HOME=$(mktemp -d)
trap 'rm -rf "$HOME"' EXIT
profile="$HOME/.local/share/dev.nuxel.OpenBWWeb"
mkdir -p "$profile"
echo preserved > "$profile/marker"
dnf -y install "$rpmfile"
rpm -V nuxel-openbw
test -x /usr/bin/nuxel-openbw
test "$(nuxel-openbw --version)" = "$version"
cmp /usr/share/nuxel-openbw/VERSION ../VERSION
cmp /usr/share/icons/hicolor/256x256/apps/dev.nuxel.OpenBWWeb.png ../data/dev.nuxel.OpenBWWeb.png
desktop-file-validate /usr/share/applications/dev.nuxel.OpenBWWeb.desktop
cmp /usr/bin/nuxel-openbw ../src/nuxel-openbw
nuxel-openbw --diagnostics | tee runtime.json
python3 -c 'import json; d=json.load(open("runtime.json")); assert d["webkitgtk_4_1"]!="UNAVAILABLE"'
(cd .. && python3 tests/jsc.py)
cat SHA256SUMS
rpm -U --replacepkgs "$rpmfile"
rpm -V nuxel-openbw
test -x /usr/bin/nuxel-openbw
test "$(nuxel-openbw --version)" = "$version"
cmp /usr/share/nuxel-openbw/VERSION ../VERSION
cmp /usr/share/icons/hicolor/256x256/apps/dev.nuxel.OpenBWWeb.png ../data/dev.nuxel.OpenBWWeb.png
rpm -e nuxel-openbw
test ! -e /usr/bin/nuxel-openbw
test ! -e /usr/share/applications/dev.nuxel.OpenBWWeb.desktop
test ! -e /usr/share/icons/hicolor/256x256/apps/dev.nuxel.OpenBWWeb.png
test ! -e /usr/share/nuxel-openbw/VERSION
grep -qx preserved "$profile/marker"
