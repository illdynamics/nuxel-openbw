<img src="data/dev.nuxel.OpenBWWeb.png" width="104" alt="Orbit and pointer icon">

# OpenBW Web for Nuxel

**0.1.0 · development build** · [Actions and RPMs](https://github.com/illdynamics/nuxel-openbw/actions/workflows/rpm.yml) · [Hardware checklist](docs/starcraftageddon/hardware-acceptance.md)

Launch [OpenBW Web](https://openbw.heiner.ai/) in its own Wayland window
with an isolated, persistent WebKitGTK profile. This unofficial desktop
launcher contains no game, web mirror, browser or proprietary assets.
An internet connection is required. The service controls its own downloads,
storage, availability and caching. Allow for a substantial initial download.

## Install

Download the **nuxel-openbw-noarch** artifact from a successful Actions run
for your chosen commit. Extract into a fresh directory, inspect the RPM
and confirm the checksum against the run log. Development packages are unsigned.

```sh
sha256sum -c SHA256SUMS
sudo dnf install ./nuxel-openbw-0.1.0-1.noarch.rpm
nuxel-openbw --diagnostics
nuxel-openbw
```

Launch as your desktop user. The application menu entry is **OpenBW Web**.
For a docked session use `nuxel-openbw --maximized` or `--fullscreen`.
F11 toggles fullscreen. Escape also reaches the page. A second launch
normally raises the existing window. Quit before changing launch mode.

The target is native Linux on Galaxy S10+ and S10 with a keyboard and mouse.
The RPM uses the system's Python 3, PyGObject, GTK3 and WebKitGTK 4.1.
Desktop discovery in Nuxel Home, actual site compatibility, pointer capture,
sound, HDMI output and sustained performance await device testing.
No disconnected gameplay or end-to-end zero-copy claim is made.

## Privacy and troubleshooting

- Each XDG data, cache and config root gets a private `dev.nuxel.OpenBWWeb`
  directory. WebKit owns website data and cache. No URL overrides are accepted.
  Confirming a link opens the system browser with **its own** user session.
- A blank desktop entry can mean the shell only indexes its registry.
  Run from a terminal inside the Wayland session. Check installed files with
  `rpm -V nuxel-openbw` and available bindings with `--diagnostics`.
- If a page fails, check the network and clock, then choose Retry. TLS and
  sandbox checks remain in force. The launcher cancels downloads, including
  replay exports. The host does not change remote resources.
- Quit before upgrading with `sudo dnf upgrade ./nuxel-openbw-*.noarch.rpm`.
  Use a directory containing just the new package. To uninstall, run
  `sudo dnf remove nuxel-openbw`. Personal data survives removal.

See [installation](docs/starcraftageddon/installation.md), [rollback](docs/starcraftageddon/rollback.md),
[design and qualification](docs/starcraftageddon/README.md), [building](CONTRIBUTING.md),
[security](SECURITY.md), [MIT license](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
