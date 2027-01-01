#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
spec=packaging/rpm/nuxel-openbw.spec
python3 packaging/rpm/artifact.py check
version=$(src/nuxel-openbw --version)
name=nuxel-openbw-$version
top=$(mktemp -d)
trap 'rm -rf "$top"' EXIT
mkdir -p "$top"/{SOURCES,SPECS,BUILD,RPMS,SRPMS,BUILDROOT}
mkdir -p dist
test ! -L dist
find dist -maxdepth 1 -type f -name "nuxel-openbw-*.rpm" -delete
tar -czf "$top/SOURCES/$name.tar.gz" --transform="s,^,$name/," \
  packaging/rpm/home.py packaging/rpm/home-launch Makefile VERSION LICENSE THIRD_PARTY_NOTICES.md src/nuxel-openbw \
  --transform="s,docs/starcraftageddon/,," docs/starcraftageddon/installation.md \
  data/dev.nuxel.OpenBWWeb.{desktop,png}
rpmbuild --define "app_version $version" --define "_topdir $top" -bb "$spec"
rpms=("$top"/RPMS/noarch/*.rpm)
test "${#rpms[@]}" = 1
file=$(basename "${rpms[0]}")
install -m644 "${rpms[0]}" dist/
(cd dist && sha256sum "$file" > SHA256SUMS && sha256sum -c SHA256SUMS)
