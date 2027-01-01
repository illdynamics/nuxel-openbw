# R2 · Physical acceptance

**All items pending.** Start in cs/starcraftageddon-r1, with the PR open.
Use a Galaxy S10+ SM-G975F (beyond2lte) running native Nuxel ARM64,
a powered dock, keyboard, mouse, external display and internet. Record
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
5. Check native resolution and landscape window placement at 1280×720,
   1920×1080, 2560×1440 and internal landscape where supported. Verify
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
