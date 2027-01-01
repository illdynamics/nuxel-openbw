#!/usr/bin/env bash
# Run only in the disposable Fedora CI container.
set -euo pipefail
test "${CI:-}" = true
cd dist
sha256sum -c SHA256SUMS
rpmfile=(./*.rpm)
test "${#rpmfile[@]}" = 1
test "$(rpm -qp --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}.rpm' "$rpmfile")" = "${rpmfile#./}"
rpm -qpR "$rpmfile"
rpm -qplv "$rpmfile"
rpm -qp --qf '[%{FILEUSERNAME}:%{FILEGROUPNAME} %{FILEMODES:perms} %{FILENAMES}\n]' "$rpmfile" |
  awk '$1 != "root:root" || $2 !~ /^-r(w-|-x|--|wx)r(-x|--)r(-x|--)$/ {exit 1}'
dnf -y install "$rpmfile"
rpm -V nuxel-openbw
desktop-file-validate /usr/share/applications/dev.nuxel.OpenBWWeb.desktop
cmp /usr/bin/nuxel-openbw ../src/nuxel-openbw
nuxel-openbw --diagnostics | tee runtime.json
python3 -c 'import json; d=json.load(open("runtime.json")); assert d["webkitgtk_4_1"]!="UNAVAILABLE"'
rpm -U --replacepkgs "$rpmfile"
rpm -V nuxel-openbw
rpm -e nuxel-openbw
test ! -e /usr/bin/nuxel-openbw
test ! -e /usr/share/applications/dev.nuxel.OpenBWWeb.desktop
test ! -e /usr/share/icons/hicolor/256x256/apps/dev.nuxel.OpenBWWeb.png
