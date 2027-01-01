# Contributing

Use a feature branch in this repository. Keep Nuxel OS, global settings,
ordinary browser profiles, game resources, account data and live logs out
of changes. Preserve the fixed origin, sandbox and explicit package manifest.

On Fedora with the system GTK3, WebKitGTK 4.1 and Python GObject packages:

```sh
sudo dnf install make python3 nodejs desktop-file-utils rpm-build tar gzip
make check
python3 tests/jsc.py
make rpm
(cd dist && sha256sum -c SHA256SUMS)
git diff --check
```

The build produces a single noarch binary RPM in dist. CI uses an ephemeral
Fedora container for installation, verification, reinstall and removal.
Never run the CI transaction script on a workstation or phone.
The Wayland job uses a private Weston socket and substitutes the initial
network call. CI uses Playwright Core with sandboxed Chrome for the local input fixture.
Only open tests/fixture.html locally in a disposable browser
profile. It is intentionally excluded from the RPM.

Update VERSION, the README badge, changelog and acceptance results
together. The release job accepts matching stable vMAJOR.MINOR.PATCH tags
starting at major 1 after verification. Only tag a reviewed main commit
after hardware acceptance. Do not tag R1.

VERSION is the only application version input. Use three decimal components
with no leading zeroes. The build supplies the spec macro app_version.
Change Release in the spec only for packaging revisions. Installed scripts
read /usr/share/nuxel-openbw/VERSION. The CI artifact records the checked-out
commit. Manual dispatch becomes available once the workflow is on main.
