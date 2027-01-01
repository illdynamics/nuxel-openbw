# Runtime decision

Read-only baseline [Nuxel 1aa49bc](https://github.com/illdynamics/nuxel/tree/1aa49bccc62c3be28eaab3af36e337c3222a34a7).
Paths below are relative to that revision.

- `shell/nuxel-browser-native/nuxel_browser_native.py` is the canonical
  top-level GTK3/PyGObject browser. The browser app.json labels the local
  viewer legacy. The native browser accepts an environment URL, uses its
  own settings and shares a Back control path. Invoking it directly would
  couple sessions. This small host uses the same WebKit2 4.1 API.
- `images/s10plus/build-phone-rootfs-inside-fedora.sh` includes GTK3,
  python3-gobject and webkit2gtk4.1, builds the A45 Home host and stages
  graphics helpers. The Home host uses local bridge policy and injected JS.
  Neither that privileged environment nor its cache reset is appropriate here.
  The separate GTK4 launcher in pwa/launcher expects a Flatpak manifest and
  bridge socket. We reuse the per-app data manager pattern.
- Firefox has separate RPM and Flatpak policies in configs/nuxel/browser.
  No Chromium-specific requirement emerged in the target image inputs.
  Neither is installed or silently selected. R2 must test actual Wasm, focus,
  pointer lock, Web Audio, storage, worker and service compatibility.
- The Book Player RPM demonstrates noarch Python packaging. The launcher
  follows XDG desktop and hicolor conventions. Nuxel Home merges its
  static catalogue with the bridge registry on focus and every 30 seconds.
  XDG installation alone left the launcher absent. The RPM now owns a
  copy of the original PNG under /usr/share/nuxel/assets/app-icons and
  manages its own native entry in /etc/nuxel/app-registry/app_registry.json.
  Install and upgrade deduplicate the package ID. Final erase removes it.
  The helper checks schema and ownership of the entry, locks the directory,
  preserves file owner and mode, and replaces the file atomically.
- The installed bridge runs unlisted native app IDs as root. The fixed
  Home entry point drops groups, GID and UID to the nuxel account and
  builds a fresh environment for that user's Wayland and D-Bus session.
  It accepts no arguments. Only then does it exec the isolated launcher.
  The XDG desktop entry continues to launch the same host directly.
  The OS bridge, allowlists and browser configuration remain untouched.

## Lifecycle and isolation

Gtk.Application uses dev.nuxel.OpenBWWeb for activation and window identity.
The profile directory holds a kernel flock while the primary instance runs.
The lock is released on process exit. Data and cache go to distinct WebKit
base directories in XDG_DATA_HOME and XDG_CACHE_HOME. The XDG_CONFIG_HOME
subdirectory is reserved for host preferences. Relative roots fall back to
standard home defaults. Persistent cookies use a dedicated SQLite store.
No credential vault or session restore is enabled. IndexedDB, local storage,
service workers and cache storage are managed by this context. Verify actual
persistence and separation on target. Desktop audio and portals remain shared.

The host embeds no remote code. A navigation policy accepts HTTPS on
openbw.heiner.ai and default port only. It also checks main-resource responses.
Cross-origin frame navigations can be blocked. WebKit handles ordinary
subresources. The remote origin's manifest, service-worker registration,
offline policy and cross-origin isolation headers remain unverified.

## Presentation

Follow release/s10plus/gpu/nuxel-graphics-profile and tools/s10plus/a45/nuxel-pwa-host.c.
Inherit the session profile or read the installed helper's `env webkit`
output with a fixed key list, without shell evaluation. Apply the A45 GTK3
GL paint rule only for suitable profiles. Preserve software recovery.
No GPU driver, compositor, global variable, scale or connector is changed.

The SMOOTHAGEDDON buffer architecture and PR 146 describe a Mali kbase
path with /dev/mali0, linear udmabuf, surfaceless EGL and Phoc linux-dmabuf
v3. A missing DRM render node alone cannot classify this system as software.
The helper can disable GBM discovery while retaining DMA-BUF negotiation.
WebKit and the compositor own allocation, import, export, formats, modifiers
and synchronization. The launcher performs no frame capture or pixel copy.
A CPU memfd may back shared memory independently of GPU buffer transport.
Neither a capability nor a descriptor proves presentation or zero-copy.

Measure Wasm simulation, CPU drawing, canvas acceleration, texture uploads,
browser compositing, Wayland submission and compositor-to-display transfer
separately. Home measurements cannot be assigned to this app. External fb1
may involve a CPU conversion even if the internal panel path avoids it.
