"""Private Weston session only. Exercise the real host without making site requests."""
import json
import os
from pathlib import Path
import runpy
import tempfile
from unittest.mock import patch

host = runpy.run_path("src/nuxel-openbw")
ui = host["toolkit"]()
Gdk, Gio, GLib, Gtk, wk = ui
assert host["wayland"]()
assert Gtk.init_check()[0]
assert "Wayland" in type(Gdk.Display.get_default()).__name__
GLib.set_prgname(host["APP_ID"])
app = Gtk.Application(application_id=host["APP_ID"])
assert app.register(None)
requests = []


def local_request(view, uri):
    requests.append(uri)


with tempfile.TemporaryDirectory() as home, patch.dict(os.environ, HOME=home), \
        patch.object(wk.WebView, "load_uri", local_request):
    for kind in ("DATA", "CACHE", "CONFIG"):
        os.environ["XDG_" + kind + "_HOME"] = home + "/" + kind
    dirs = host["paths"]()
    fd = host["acquire"](dirs)
    host["run_window"](ui, app, dirs, "windowed")
    win = app.get_windows()[0]
    stack = win.get_child()
    view = stack.get_visible_child()
    manager = view.get_context().get_website_data_manager()
    assert view.get_context().get_sandbox_enabled()
    assert manager.get_base_data_directory() == str(dirs["data"])
    assert manager.get_base_cache_directory() == str(dirs["cache"])
    assert manager.get_tls_errors_policy() == wk.TLSErrorsPolicy.FAIL
    assert view.get_settings().get_enable_fullscreen()
    assert requests == [host["ORIGIN"]]
    err = GLib.Error.new_literal(wk.NetworkError.quark(), "offline", wk.NetworkError.FAILED)
    view.emit("load-failed", wk.LoadEvent.STARTED, host["ORIGIN"], err)
    assert stack.get_visible_child_name() == "error"
    stack.get_visible_child().get_children()[1].clicked()
    assert requests == [host["ORIGIN"]] * 2
    assert stack.get_visible_child_name() == "web"
    win.destroy()
    assert not app.get_windows()
    # Initial fullscreen must wait for mapping and never reassert after Escape.
    calls = []
    with patch.object(Gtk.ApplicationWindow, "fullscreen",
                      lambda window: calls.append(window.get_mapped())):
        host["run_window"](ui, app, dirs, "fullscreen")
        win = app.get_windows()[0]
        assert not calls
        clock = win.get_frame_clock()
        clock.emit("after-paint")
        clock.emit("after-paint")
        assert calls == [True], calls
        win.destroy()
    os.close(fd)
    print("Wayland window, sandbox, data manager, network error, retry, shutdown passed")

# Separate local document. Never evaluate scripts in the hosted view.
with tempfile.TemporaryDirectory() as tmp:
    dirs = {key: Path(tmp) / key for key in ("data", "cache", "config")}
    fd = host["acquire"](dirs)
    context = host["context_for"](wk, dirs)
    probe = wk.WebView.new_with_context(context)
    loop = GLib.MainLoop()
    titles = []

    def result(view, _):
        if view.get_title():
            titles.append(view.get_title())
            loop.quit()

    probe.connect("notify::title", result)
    GLib.timeout_add_seconds(25, loop.quit)
    js = Path("tests/wasm.js").read_text()
    probe.load_html("<script>" + js + """
      const report = checkWasm();
      const pad = document.createElement('div');
      for (const [type, event] of [['keydown', KeyboardEvent], ['mousedown', MouseEvent]]) {
        pad.addEventListener(type, () => report[type] = true);
        pad.dispatchEvent(new event(type));
      }
      report.audio = !!window.AudioContext;
      report.fullscreen = !!pad.requestFullscreen;
      report.lock = !!pad.requestPointerLock;
      document.title = JSON.stringify(report);
    </script>""", None)
    loop.run()
    assert titles, "WebKit local document did not report within 25 seconds"
    report = json.loads(titles[-1])
    print("WebKit fixture", report)
    assert all(report[k] for k in ("execution", "growth", "keydown", "mousedown"))
    probe.destroy()
    os.close(fd)
