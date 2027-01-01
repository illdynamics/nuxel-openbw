# R1 offline qualification · 2027-01-01

The GitHub Actions run for each commit owns its exact SHA256SUMS. Use the
artifact from the reviewed PR run. Rebuilding can change the RPM checksum.
Run `make check`, `python3 tests/jsc.py`, then `make rpm` on Fedora.
See [contributing](../../CONTRIBUTING.md) and [installation](installation.md).

[ARM64 and Wayland checkpoint](https://github.com/illdynamics/nuxel-openbw/actions/runs/53176085971)
at 3314101 ran 31 Python tests with zero failures. A Fedora 44 aarch64
container built nuxel-openbw-0.1.0-1.noarch.rpm, verified the package file
list, root ownership and modes, installed with DNF, checked rpm -V and
desktop syntax, reinstalled and removed it. It resolved WebKitGTK 2.54.5.
Node and ARM64 JavaScriptCore ran the generic Wasm module and memory growth
test and validated SIMD. No JIT tier or game execution was measured.

The x86_64 Weston job created a GTK3 WebKit view, checked base directories,
sandbox and TLS policy, synthesized a failed load, retried and closed.
It intercepted load_uri to avoid external traffic. Headless seat and EGL
warnings limit this result to window and policy behaviour. Local Debian
lacked the WebKit typelib and rpmbuild and denied AF_UNIX creation. The
socket test passed in Fedora. Staged upgrade coverage replaces a fixture
file. RPM reinstall does not qualify a real earlier release upgrade.

Read-only reference checks on the cached 8644b8f2 tree passed 7 A69 PWA
invariants, 8 graphics linear DMA-BUF tests, 25 PWNAGE-96000 checks and the
SMOOTHAGEDDON sampler checks. The PWA and graphics test functions were
invoked directly with temporary paths because pytest was unavailable.
Compared browser, A45 host, profile helper, Fedora image, registry, Book
Player spec and buffer architecture blob IDs with 1aa49bc on main.
No Nuxel source changes, live site session or phone access.

[Input fixture](https://github.com/illdynamics/nuxel-openbw/actions/runs/53176341384)
at 18d4f1b exercised synthetic keyboard, wheel, drag, right and double click,
fullscreen, pointer lock and a running AudioContext on a local HTML page in
sandboxed Chrome. It resized to 720p, 1080p, 1440p and 1520×720. This
fixture was not cross-origin isolated and exposed no SharedArrayBuffer.
The test did not play audio or measure real device inputs.

## R1.1 checks

Run make check for malformed versions, metadata, unexpected RPMs, checksum
mismatch and download cancellation. Fedora verifies the installed version,
icon and profile marker through reinstall and removal. Weston also runs a
separate local WebKit document to probe Wasm and synthetic DOM events.
These probes do not demonstrate hardware input or remote gameplay. Use the
[PR results](https://github.com/illdynamics/nuxel-openbw/pull/1) for the run
and exact package digest.
