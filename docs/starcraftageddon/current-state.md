# R1 handoff

The development package is nuxel-openbw 0.1.0-1 noarch. Source branch
cs/starcraftageddon-r1 remains separate from main. [CI](https://github.com/illdynamics/nuxel-openbw/actions/workflows/rpm.yml)
retains development artifacts for 30 days. No release tag.

Use the latest green PR run, record its commit and SHA256SUMS, and follow
[physical acceptance](hardware-acceptance.md) before considering a release.
No handset has been tested. Open questions include site compatibility,
desktop discovery, sandbox support on the vendor kernel, actual GPU and
buffer paths, audio, input, displays, reconnect and sustained performance.
The launcher intentionally cancels downloads. Local fixture capability
does not establish remote app behaviour.

## R1.1

The authoritative version is in VERSION. Use the exact source SHA, run and
artifact in [PR 1](https://github.com/illdynamics/nuxel-openbw/pull/1) and
the bundled BUILD-INFO.json. Follow the [retrieval commands](installation.md).
The original menu icon remains in the RPM. Repository branding is separate.
