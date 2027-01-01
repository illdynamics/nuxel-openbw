# Rollback

Close all launcher windows. Confirm diagnostics show no active profile
holder and verify with the desktop process monitor. Back up the private
dev.nuxel.OpenBWWeb folders in your XDG data, cache and config roots to
user-only storage. Defaults are ~/.local/share, ~/.cache and ~/.config.
Keep the previous RPM and checksum together.

For a rollback across the Home registration boundary (revision 4 to
revision 3 or earlier), remove the current package first so final erase
unregisters its drawer entry, then install the verified older RPM.
For a downgrade between registry-aware versions, follow the steps below.

Validate the prior package with `sha256sum -c SHA256SUMS` in its own
directory. Preview with `sudo dnf downgrade --assumeno ./*.noarch.rpm`,
review dependencies and run `sudo dnf downgrade ./*.noarch.rpm`.
Verify using `rpm -V nuxel-openbw`. An older WebKit may not read newer
profile formats. Keep the newer data intact and restore a matching backup
only when necessary, while closed. Do not downgrade system WebKit for this.

For first-install rollback use `sudo dnf remove nuxel-openbw` after reviewing
the transaction. No system graphics changes or reboot are required.
