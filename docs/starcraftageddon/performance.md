# R2 measurement sheet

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
