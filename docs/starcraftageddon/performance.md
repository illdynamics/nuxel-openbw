# R2 · Galaxy S10+ measurements, 2027-01-01

## Environment and scope

BEYOND2LTE EUR Exynos 9820, aarch64, Nuxel v0.9.90-beta from
/usr/share/nuxel/VERSION, Fedora 43 base, kernel 4.14.253-g73727632c863-dirty.
The generic os-release identity was masked. Initial available RAM 5229 of
7431 MiB, 5.8 GiB filesystem free, battery full. Initial BIG / G3D / battery
52 / 38 / 28.6 °C. Native Phoc Wayland session as nuxel, GTK 3.24.52,
WebKitGTK 4.1 version 2.54.1. Internal DECON 720×1520 at 60 Hz and scale 2.
PipeWire default sink alsa_output.hw_0_1. Initially no external output, physical
keyboard or mouse enumerated. The setup page extends beyond the narrow
portrait viewport. Recheck landscape placement and pointer alignment docked.

## Browser comparison, setup only

A is WebKit MiniBrowser with sandbox enabled and a disposable profile.
B is the installed 0.1.0-2 launcher. Same URL, WebKit build, graphics
environment, display, power source and no gameplay input. A ran first.
Profile histories and browser chrome differ. Six new processes per host,
reusing each profile. The AT-SPI endpoint is the first accessible document
named OpenBW, sampled about every 50 ms. It may precede visible controls.
No disk cache flush, true cold-cache, first-frame or usable UI timing.
One earlier B series stopped after a six-second SIGTERM timeout. The
process later exited. Used normal Wayland close for the complete series.

| Measurement | A | B |
|---|---|---|
| First three starts (ms) | 4233, 2421, 2708 | 2618, 2647, 3061 |
| Next three starts (ms) | 2795, 2630, 2413 | 2651, 2778, 2887 |
| BIG at short-run samples (°C) | 43–47 | 55–64 |
| Separate follow-up, RSS / PSS at 4 s (MiB) | 447.2 / 187.5 | 450.4 / 201.1 |
| RSS / PSS at 33 s (MiB) | 449.7 / 187.6 | 437.4 / 194.7 |
| FDs at 4 / 33 s | 181 / 186 | 210 / 175 |
| CPU, 16–29 s samples (% of one core) | 0–0.5 | 0–0.7 |
| BIG / G3D follow-up ranges (°C) | 42–53 / 39–43 | 42–47 / 39–42 |

Short B samples 2–4 seconds after document discovery showed 80.5–94.5%
CPU and 13–33% device GPU utilization. Exclude one partial sample.
A showed 0–2.5% CPU and 0% GPU at those points. In the follow-up B
reached 457.6 MiB RSS, 206.5 MiB PSS and 215 FDs before six helpers
exited. Discard the CPU interval spanning their exit. Summed RSS can
count shared pages twice. CPU uses proc tick deltas at 100 Hz. PSS uses
smaps_rollup. Device GPU clock and utilization read zero at the four-second
follow-up samples. CPU policies ranged from 507 to 2314 MHz across hosts.
These brief, thermally unmatched runs establish no performance winner.
No change to the graphics profile. Gameplay, sustained growth, throttling,
audio gaps, lag, FPS and frame interval percentiles remain UNKNOWN.

## Graphics and buffer path

- Nuxel fully-accelerated profile, Panfrost Mali-G76 MC12, Kbase screen
  initialized despite Mesa loader warnings. Both host and sandboxed web
  process mapped EGL/GLES and opened mali0. No separate GPU process seen.
  Device reset and MMU fault counters read zero. Root GPU status identified
  Phoc acceleration. Home-specific WebKit and scanout flags cannot certify
  this app. Per-layer acceleration and fallback remain UNKNOWN.
- Wayland linux-dmabuf v3 advertised linear AR24 and XR24. Client traces
  showed add with plane FD and modifier 0, AR24 create_immed, attach and
  release cycles. The host and web process held 6 and 33 udmabuf FDs in
  one snapshot. This supports allocation and FD submission. Independent
  compositor import, direct scanout and every intermediate copy are unverified.
  No app-specific presented timestamps observed. Releases are not frames.
- Observed wayland-cursor and WebKitSharedMemory memfds, bwrap memfd and
  a wl_shm pool. Descendants exited on close. Per-buffer lifetime and
  sustained FD growth remain unverified. Hosted openbw.js revision
  469d2037e2fd uses Wasm, Web Audio and Canvas 2D putImageData, a CPU
  pixel submission path. No WebGPU requirement identified. Upload cost,
  copy count and end-to-end zero-copy remain UNKNOWN.
- A separate sandboxed handset fixture executed Wasm with growth, typed
  arrays and SIMD validation. Canvas 2D, WebGL and WebGL2 contexts worked.
  navigator.gpu was absent. AudioContext initialized suspended at 44100 Hz.
  The GStreamer scanner warned of missing libSoundTouch.so.2. Check actual
  sound before attributing any impact. No hosted match was started.

## USB landscape baseline

With the internal display rotated 90 degrees at scale 1, the first 30
ten-second samples after spectator setup covered five minutes of idle
time. Eight processes, CPU 0.1–2.5% of a core, RSS 454.9–455.3 MiB,
PSS 202.0–204.6 MiB, 264–266 FDs. Both memfd and DMA-BUF descriptors
were observed throughout. BIG 63–73 °C and G3D 53–55 °C. CPU policies
442–1950, 507–2314 and 2236–2530 MHz. GPU clock and busy read zero.
The native DECON presenter reported no new completions during the static
portion sampled. Its five-second FPS and interval summaries are global.
Do not report these idle readings as gameplay or app-specific timings.

## Measurement procedure for the docked run

Use a fresh disposable standard-browser profile for A and the dedicated
launcher for B. Match WebKit build, URL, display, scene, network, input,
audio, starting temperature and power. Record three cold process launches
(without deleting user data) and three warm launches. Time invocation to
first visible frame and usable UI separately. State cache conditions.
Collect a 15–30 minute steady session at 10 second intervals, with explicit
samples at start, 5, 15 and, if reached, 30 minutes. Stop on system warnings.

| Evidence | A | B |
|---|---|---|
| Cold / warm / interactive latency (ms) | — | — |
| RSS at 0 / 5 / 15 / 30 min (MiB), peak and growth | — | — |
| CPU % of one core, GPU busy %, FD change | — | — |
| Presented frames/s, interval p50 / p95 / p99 (ms) | — | — |
| Temperature range, frequency changes, throttling | — | — |
| Battery power / external power, audio gaps, input lag | — | — |
| DMA-BUF capability / use, memfd use, zero-copy proof | — | — |

A dash means unmeasured. Use application-specific presentation timestamps
where available. Sort successive intervals and interpolate percentiles at
(n−1)×p. Do not substitute refresh rate, JS callbacks or simulation ticks.

```sh
# Separate terminal, same user. Keep samples local for review.
umask 077
dir=$(mktemp -d)
for i in $(seq 0 90); do
  nuxel-openbw --diagnostics > "$dir/$(date +%s).json" || break
  [ "$i" = 90 ] || sleep 10
done
```

Record actual sample times. The sampler uses the user's profile flock and
readable descendant /proc counters. It estimates CPU over 250 ms, sums RSS
(shared pages may be counted twice) and can miss short-lived processes.
A null tree means inactive or inaccessible. FD observations identify an
object, not its use in presentation. A test memfd is always closed.
Thermal and power arrays contain available raw sysfs values only. Record
zone identities locally. Profile selection is a fresh configuration query,
not a reading of the browser renderer. Supplement with read-only Nuxel
graphics and compositor tools where possible. Do not infer dropped frames,
power, throttling, fallback or acceleration from missing samples.
