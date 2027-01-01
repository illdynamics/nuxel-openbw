<p align="center">
  <img src="assets/branding/nuxel-openbw-banner.svg" width="100%" alt="Nuxel × OpenBW Web — Native Linux. Pocket-sized hardware. Desktop-class gaming.">
</p>

<h1 align="center">NUXEL × OPENBW WEB</h1>
<p align="center">
  <a href="VERSION"><img alt="Development version" src="https://img.shields.io/badge/version-0.1.0-00def5"></a>
  <a href="https://github.com/illdynamics/nuxel-openbw/actions/workflows/rpm.yml"><img alt="Build status" src="https://github.com/illdynamics/nuxel-openbw/actions/workflows/rpm.yml/badge.svg?branch=cs%2Fstarcraftageddon-r1"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-2288df"></a>
  <img alt="RPM noarch" src="https://img.shields.io/badge/RPM-noarch-ffb02e">
  <img alt="Linux ARM64 target" src="https://img.shields.io/badge/target-Linux%20ARM64-2288df">
  <img alt="Wayland" src="https://img.shields.io/badge/display-Wayland-00def5">
  <img alt="WebAssembly fixture" src="https://img.shields.io/badge/fixture-WebAssembly-2288df">
</p>

An unofficial launcher for [OpenBW Web](https://openbw.heiner.ai/) on
[Nuxel Linux](https://github.com/illdynamics/nuxel) smartphones. Open the hosted
app in a dedicated Wayland window, keep its data separate from your everyday
browser and use the phone's existing WebKitGTK and graphics stack.

[Development builds](https://github.com/illdynamics/nuxel-openbw/actions/workflows/rpm.yml) ·
[Installation](docs/starcraftageddon/installation.md) ·
[Hardware checklist](docs/starcraftageddon/hardware-acceptance.md) ·
[Changelog](CHANGELOG.md)

## Getting started

The targets are the Galaxy S10+ (beyond2lte) and S10 (beyond1ltexx) running
native ARM64 Linux. The S10+ has reached the hosted setup screen. Desktop gameplay is still pending. The noarch RPM requires
DNF, Python 3, PyGObject, GTK3, WebKitGTK 4.1, a working Wayland session and
internet access. DNF resolves package dependencies.

Choose a successful run for the desired branch and commit. Download
**nuxel-openbw-noarch** under Artifacts and extract it in a fresh directory.
Sign in to GitHub if prompted. These unsigned development builds expire after
30 days. Match the commit and digest in BUILD-INFO.json against the run log.

```sh
sha256sum -c SHA256SUMS
sudo dnf install ./*.noarch.rpm
nuxel-openbw --diagnostics
nuxel-openbw
```

Choose **OpenBW** in a desktop menu or use the command line as your
regular user. The launcher supports windowed, maximized and fullscreen
startup, connection retry and single-instance activation. Quit before
switching startup modes.

## Docked play and input

Connect a monitor, keyboard and mouse. Start with `nuxel-openbw --maximized`,
move the window using your compositor and press F11 to toggle fullscreen.
Use `--fullscreen` for direct entry or `--windowed` for the default.
Escape exits host fullscreen and reaches WebKit. Confirm pointer release,
drag, right click, scrolling, keyboard shortcuts, scaling and sound during R2.
The launcher leaves display selection and audio routing to the desktop.

## Architecture

```mermaid
flowchart TD
    Site["Hosted OpenBW Web"] --> APIs["WebAssembly and browser APIs"]
    APIs --> Host["Isolated WebKitGTK window"]
    Input["Keyboard and mouse"] --> Host
    Host --> Audio["System audio"]
    Host --> Session["Nuxel Wayland compositor"]
    Host -.-> Mem["memfd when available"]
    Host -.-> Buffers["DMA-BUF if negotiated"]
    Buffers -.-> Session
    Session --> Phone["ARM64 phone display"]
    Session --> Dock["External monitor"]
```

### GPU acceleration and shared memory

The host follows the Nuxel WebKit graphics profile, including software
fallback. WebKit and the compositor negotiate buffers. A memfd can back
shared memory. A DMA-BUF may let components share a graphics buffer.
Neither demonstrates end-to-end zero-copy. Canvas rendering, composition,
display transfer and WebGPU use require separate evidence.
[Read the design decision](docs/starcraftageddon/architecture.md).

### Diagnostics and profile isolation

`nuxel-openbw --diagnostics` prints JSON with detected capabilities,
configured profile, readable process counters and unverified fields.
Run it again while the app is open. An absent sample can mean limited access.

The launcher creates private dev.nuxel.OpenBWWeb directories under XDG
data, cache and config roots. WebKit stores cookies and site data separately.
The host accepts only the configured site. Confirmed external links open in
your system browser with its own session. See [security](SECURITY.md).

### Network and offline limits

The site controls downloads, caching and availability. A first visit may
use substantial bandwidth. Offline gameplay is unverified. No engine, game
files, mirror or credentials ship in the package. Replay exports remain
blocked pending a safe user-approved export test.

## Build, upgrade and remove

```sh
make check
make rpm
(cd dist && sha256sum -c SHA256SUMS)
```

See [build prerequisites](CONTRIBUTING.md). To upgrade, quit and run
`sudo dnf upgrade ./*.noarch.rpm` with only the new RPM present.
Review the transaction before accepting `sudo dnf remove nuxel-openbw`.
Removal preserves your profile. [Rollback guide](docs/starcraftageddon/rollback.md).

### Troubleshooting

- Missing drawer entry? Return to Home and allow 30 seconds for the registry refresh. Report a missing icon or failed tap as a release blocker.
- Failed startup? Check `rpm -V nuxel-openbw` and the WebKit version in diagnostics.
- Connection error? Check network and clock, then select Retry. Keep TLS and sandbox protections enabled.

## Qualification and roadmap

| Stage | Evidence or remaining work |
|---|---|
| R1 engineering | Launcher, private profile, desktop entry, original icon and RPM implemented |
| Offline checks | ARM64 Fedora transactions, Wasm, Weston window and local browser fixtures. [Evidence](docs/starcraftageddon/offline-qualification.md) |
| R2 handset | [S10+ measurements](docs/starcraftageddon/performance.md) cover setup only. Docked gameplay, settings, input and sound remain open. |
| R3 release | After device acceptance, review and tag the qualified version |

## Credits and license

Thanks to the independent OpenBW Web, WebKitGTK and Nuxel projects.
This launcher is unofficial. Original launcher code is [MIT licensed](LICENSE).
Read [third-party notices](THIRD_PARTY_NOTICES.md) for scope.
