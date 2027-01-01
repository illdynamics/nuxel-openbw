#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
spec=packaging/rpm/nuxel-openbw.spec
version=$(src/nuxel-openbw --version)
name=nuxel-openbw-$version
top=$(mktemp -d)
trap 'rm -rf "$top"' EXIT
mkdir -p "$top"/{SOURCES,SPECS,BUILD,RPMS,SRPMS,BUILDROOT} dist
tar -czf "$top/SOURCES/$name.tar.gz" --transform="s,^,$name/," \
  Makefile LICENSE README.md THIRD_PARTY_NOTICES.md src/nuxel-openbw \
  data/dev.nuxel.OpenBWWeb.{desktop,png}
rpmbuild --define "_topdir $top" -bb "$spec"
rpms=("$top"/RPMS/noarch/*.rpm)
test "${#rpms[@]}" = 1
file=$(basename "${rpms[0]}")
install -m644 "${rpms[0]}" dist/
(cd dist && sha256sum "$file" > SHA256SUMS && sha256sum -c SHA256SUMS)
