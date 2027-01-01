"""Private Weston session only. Exercise the real host without making site requests."""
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
    os.close(fd)
    print("Wayland window, sandbox, data manager, network error, retry, shutdown passed")
