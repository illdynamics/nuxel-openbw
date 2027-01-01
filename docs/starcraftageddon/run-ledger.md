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

## 2027-01-01 · R2 physical run

- Verified R1.1 at 3b8d07cf, run 53179260374, SHA-256
  `5655b491898ecbeee78247b4b2829a2801474e8072e6103ce21818ff7508af39`.
  Installed header matched the artifact and rpm -Vp was clean. Retained
  that package for rollback and backed up private data locally after close.
- R1 reported one process for an eight-process tree. The vendor kernel
  lacks task children files and labels DMA-BUF descriptors
  `anon_inode:dmabuf_udmabuf`. Added same-user PPID traversal and a
  regression covering both differences. No rendering flags changed.
- [Build 53186267575](https://github.com/illdynamics/nuxel-openbw/actions/runs/53186267575)
  at `46a1a8aac47bdc09ef0be66dec0949cc04492044` passed Fedora ARM64
  verification and sandboxed Weston. All 35 Python tests passed on the phone.
  [Artifact 18420293005](https://github.com/illdynamics/nuxel-openbw/actions/runs/53186267575/artifacts/18420293005)
  matched the Actions ZIP digest and BUILD-INFO. Unsigned development RPM
  `nuxel-openbw-0.1.0-2.noarch.rpm` SHA-256
  `eeb18722d6863858b9594997dbe9e5b4979586623f5823f07957f6e149cb2b3a`.
- Reviewed requirements, manifest, permissions and DNF preview. RPM transaction
  test passed. DNF5 with repositories disabled replaced only this package.
  Verified installed NEVRA, VERSION, desktop entry, rpm -V and rpm -Vp.
  No OS edits, stable tag or publication. See [measurements](performance.md).

### Startup fullscreen correction and installed candidate

[Run 53187213369](https://github.com/illdynamics/nuxel-openbw/actions/runs/53187213369)
at `786be8314f5e0508846391e925989503e953896f` passed both mandatory
jobs, including 35 Python tests, RPM transactions and a new Weston check
for the single mapped fullscreen request. Publication skipped.
[Artifact 18421415205](https://github.com/illdynamics/nuxel-openbw/actions/runs/53187213369/artifacts/18421415205)
matched its ZIP digest, BUILD-INFO, run log and SHA256SUMS.
Installed unsigned development RPM `nuxel-openbw-0.1.0-3.noarch.rpm`,
SHA-256 `8a851b0be7f2eda2ed0b1abdcd2c0034f85e797fbd8af109d060c2ca36133f29`.
Requirements, file list and modes matched revision 2. DNF5 replaced only
the application. Installed and artifact headers matched. Verified VERSION,
desktop file, executable digest, rpm -V and rpm -Vp. Both prior RPMs retained.

The installed GTK host reproduced the revision 2 failure at 360×723.
Revision 3 reached 360×760 and synthetic Escape restored 360×723. The
test window closed and WebKit exited. Launched the desktop entry again
and verified the accessible hosted setup document. Human acceptance and
the 15-minute comparison remain open. No version promotion.

### Home registration and USB setup

The owner reported a missing drawer icon. XDG desktop entries alone do
not populate Nuxel Home. The installed bridge reads the system registry
and defaults unknown native IDs to a privileged launch context. Revision
4 registers the Home launcher and drops privileges before browser startup.
See [architecture](architecture.md). No OS source or policy edits.

- A copy of the live registry went from 51 to 52 entries, stayed at 52 on
  re-registration and returned to the original document on removal.
  All 37 Python tests passed on the handset. The first CI attempt caught
  an expected manifest ordering error. Corrected the order and reran.
- [Run 53188499642](https://github.com/illdynamics/nuxel-openbw/actions/runs/53188499642)
  at `d471a26ed9090f974e9dee804077210b67484eee` passed both jobs.
  [Artifact 18420298340](https://github.com/illdynamics/nuxel-openbw/actions/runs/53188499642/artifacts/18420298340)
  matched the ZIP digest, BUILD-INFO, build log and SHA256SUMS.
  Installed unsigned `nuxel-openbw-0.1.0-4.noarch.rpm` with SHA-256
  `dfd13c0c46fbef3274299fa202d294f1faacd4ec579c6ec47816101f7096313e`.
- Reviewed manifest, scriptlets, dependencies and DNF preview. Transaction
  test, rpm -V, rpm -Vp, desktop validation and version check passed. DNF
  upgraded only OpenBW. Browser executable digest and running PID were
  unchanged. Registry comparison found exactly the intended addition.
  Home served the PNG identical to the installed hicolor icon over HTTP.
- The CI container checked install, reinstall, removal and profile retention.
  Physical upgrade is verified. Physical cold drawer launch, pinning and
  final erase/reinstall remain open. No restart during the tester handoff.
