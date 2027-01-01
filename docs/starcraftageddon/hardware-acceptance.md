# R2 · Physical acceptance

**Partial, 2027-01-01.** The S10+ passed RPM integrity, non-root Wayland
launch, hosted setup, sandbox checks and application-scoped retry. See
[measurements](performance.md) and [ledger](run-ledger.md). The following
checklist remains the acceptance procedure. Resume with a dock and tester.
No human gameplay result is recorded.

Start in cs/starcraftageddon-r1, with the PR open.
Use a Galaxy S10+ SM-G975F (beyond2lte) running native Nuxel ARM64,
the internal landscape display, USB hub, keyboard, mouse and internet. Record
Galaxy S10 SM-G973F (beyond1ltexx) separately if available.

1. Record OS, kernel, device model, architecture, WebKit build, compositor,
   display modes, scale, audio sink, free space, memory, thermal zones and
   power source. Leave out personal identifiers. Work in the actual user
   session. No root browser, reboot, kernel change or global configuration.
2. Follow [performance](performance.md) for a pre-install baseline. Preserve
   previous RPM and private state. Follow [installation](installation.md)
   to verify SHA-256, dependencies, permissions, transaction and rpm -V.
   Confirm menu, icon, app ID and grouping. Record registry limits.
3. Launch windowed. Confirm TLS, page load and readiness. Inspect browser
   capabilities using the independent fixture in a disposable profile.
   Check the site's own manifest, storage, cache and service worker through
   browser tools where available. Do not copy resources or inject scripts.
4. Run diagnostics before, during and after launch. Compare the configured
   profile to Nuxel GPU status, renderer and application-specific counters.
   Check WebKit process health, EGL/GLES, WebGL, canvas and software fallback.
   Record Wayland formats and modifiers, actual import/export and failures,
   memfd lifecycle and evidence of CPU copies per hop. Leave gaps UNKNOWN.
5. Check internal landscape. Defer external 1280×720, 1920×1080,
   2560×1440 and mixed-display checks to R4. Verify
   aspect, pointer alignment and restoration across mixed scale, F11, page
   fullscreen, Escape, window switching and user-operated disconnect.
6. Ask the human tester once to confirm left/right clicks, double click,
   drag, wheel, arrows, Ctrl+number and Shift combinations, lock, release,
   focus recovery, shortcuts, responsiveness and actual audio. Check volume
   and focus on available speaker, Bluetooth, USB and display routes.
   No automated matches or interactions with other players.
7. Run the sustained comparison. Check ordinary browser and desktop behaviour,
   audio routing and network before and after. Stop on thermal warnings or
   instability. Do not affect management connectivity.
8. Test normal close, repeated/concurrent launch, persistent settings and
   isolated data. Compare benign markers in clean profiles only. Check
   cookies, IndexedDB, local storage, permissions, cache, workers and login
   separation. Test app-scoped network failure and retry if supported.
   Preserve caches. Check process exit and descriptor cleanup.
9. Rebuild and recheck any fixes. Record the exact tested checksum, deviations
   and evidence in the ledger. Update the PR, leave it open and untagged.
   Use [rollback](rollback.md) for a blocking failure.

## R1.1 additions

Verify BUILD-INFO.json and VERSION before installation. Compare the installed
version to VERSION. Check persistent site data across a clean restart and
verify pointer capture and audible output. For replay export, establish
whether WebKit can distinguish a user gesture and the source of a blob URL.
Keep cancellation until approval, a user-selected destination, safe basename,
no silent overwrite and no automatic execution can all be tested.

## Physical observations

The desktop entry launched the hosted setup page as dev.nuxel.OpenBWWeb
and a second activation reused the same PID and window. The icon is present.
The tester reported the missing Home entry on revision 3. Physical drawer
visibility and tap-to-launch are mandatory before release. WebKit ran in a nested PID
namespace with NoNewPrivs and seccomp filter mode 2. No fatal startup
error was visible. Hosted gameplay and its JS console remain unverified.

Profile and cache directories remained mode 0700 with stable inodes across
launches. The cookie database was mode 0600. A disposable local document
read an absent marker, wrote it, recovered it on process restart and found
it absent under a second profile. Hosted settings, cache hits and login
separation require further checks. A disposable context with a dead loopback
proxy showed the host error page. Restoring its default proxy and invoking
Retry returned the hosted title. This covers startup recovery only.

Revision 2 requested fullscreen before mapping. Phoc reported fullscreen
but GTK still reported windowed and the title bar occupied 37 logical
pixels. The same window responded correctly after mapping. Revision 3
requests fullscreen once after first paint. Test the physical keys and
page fullscreen separately on the dock.

## Internal landscape and drawer gate

The hub enumerated a Keychron K5 Max and Razer DeathAdder Essential.
DECON reported transform 90, scale 1, logical 1520×720. The setup page
fit in landscape. Bot vs Bot was checked on Lost Temple with two ZZZKBots.
No player action or match result is inferred from this setup.

Revision 4 added a native **OpenBW** entry with the existing Wayland ID.
The registry and icon endpoint checks passed. Home reported a locked
session during the drawer check. After owner unlock, check one visible
icon, cold launch as the desktop user, second tap returning to one window,
Home/Recents switching, pin and unpin. Record the owner's result. Check
final erase and reinstall after the player has finished. Block v1.0.0
until drawer visibility and tap-to-launch are physically confirmed.

For R4, consume the released RPM after provisioning the Home registry and
assets. Preserve the package registration when regenerating the OS image.
Keep the same ID in any future session-user policy. Avoid a duplicate
static tile. Verify an external monitor and mixed scaling then.
