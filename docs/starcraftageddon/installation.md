# Installation and removal

Use the verified **nuxel-openbw-noarch** artifact from the desired commit's
successful GitHub Actions run. Unzip it in an empty directory on the target.
Check the run, commit and checksum against the trusted source before using
administrator privileges. These development RPMs are unsigned.

```sh
sha256sum -c SHA256SUMS
rpm -qpi ./*.noarch.rpm
rpm -qpR ./*.noarch.rpm
rpm -qpl ./*.noarch.rpm
sudo dnf install --assumeno ./*.noarch.rpm
# Inspect the proposed transaction. The preview intentionally aborts.
sudo dnf install ./*.noarch.rpm
rpm -V nuxel-openbw
nuxel-openbw --diagnostics
nuxel-openbw --maximized
```

Run the last two commands from your regular Wayland login. Choose **OpenBW** in the application drawer. On Nuxel the RPM registers
the native launcher in the existing Home registry. Home refreshes on focus
or during its periodic poll. The icon is the original XDG artwork. The
launcher opens the dedicated WebKit profile as the graphical user. On
systems without the Nuxel registry, use the XDG desktop entry. Final
removal unregisters the launcher and preserves user data. When rolling
back to a pre-registration RPM, remove the newer RPM before installing
the older package to avoid leaving a stale drawer entry.
Use `--windowed` (default), `--maximized` or `--fullscreen` at first launch.
F11 toggles fullscreen. Escape returns control to WebKit and exits host
fullscreen. Close the window to quit.

For an upgrade, quit first, retain the previous RPM and back up your own
profile. Verify the replacement in a fresh directory, then run
`sudo dnf upgrade ./*.noarch.rpm`. To remove, review
`sudo dnf remove nuxel-openbw` before accepting. Your profile remains.
See the repository rollback guide for recovery.

## R1.1 exact build retrieval

Use the successful run ID linked in [PR 1](https://github.com/illdynamics/nuxel-openbw/pull/1).
From the checked-out feature branch with GitHub CLI authenticated, substitute
that number for RUN_ID. Transfer the resulting directory intact to Nuxel.

```sh
out=$(mktemp -d)
gh run download RUN_ID -R illdynamics/nuxel-openbw -n nuxel-openbw-noarch -D "$out"
cmp VERSION "$out/VERSION"
python3 -c 'import json,sys; assert json.load(open(sys.argv[1]))["source_commit"] == sys.argv[2]' "$out/BUILD-INFO.json" "$(git rev-parse HEAD)"
(cd "$out" && sha256sum -c SHA256SUMS)
echo "$out"
```

Check the actual build SHA and package digest against the CI log.
On the phone, use the installation procedure above from that directory.
