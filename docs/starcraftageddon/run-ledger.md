# Run ledger

## 2027-01-01 · R1

- Corrected the empty application's repository spelling. Initialized main
  at d583979 and branched to cs/starcraftageddon-r1. Nuxel remained read-only.
- 43d562e added the GTK host and icon. bf0aff0 added diagnostics.
- The first ARM build passed all unit tests and produced an RPM. Its
  ownership check rejected documentation directories. dbb8e51 replaced
  that check with an exact manifest and passed the package transaction.
- 3314101 passed the separate Wayland smoke test. See the [qualification
  record](offline-qualification.md) for reproduction and limits.
- Follow the PR checks for the current package and checksum. R2 owns all
  physical observations. No device changes or stable publication in R1.

## 2027-01-01 · R1.1

Resumed 4814b618. Centralized versioning, added repository artwork, retained
the desktop icon and extended the single development and release builder.
[PR 1](https://github.com/illdynamics/nuxel-openbw/pull/1) records the final
immutable commit, run, artifact and digest after CI. Each build records its
own identity in BUILD-INFO.json to avoid a self-referencing source hash.

[Run 53179065176](https://github.com/illdynamics/nuxel-openbw/actions/runs/53179065176)
at 40f512b passed Fedora ARM64 packaging but failed the added WebKit document
test on the Ubuntu 24.04 runner. Bubblewrap could not set up its UID map.
Moved only the Weston test job to Ubuntu 22.04. Sandbox settings are unchanged.
