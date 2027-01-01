"""Run the same generic WebAssembly checks in system JavaScriptCore, no web origin."""
import ctypes as c
import json
from pathlib import Path

lib = c.CDLL("libjavascriptcoregtk-4.1.so.0")
lib.jsc_context_new.restype = c.c_void_p
lib.jsc_context_evaluate.argtypes = [c.c_void_p, c.c_char_p, c.c_ssize_t]
lib.jsc_context_evaluate.restype = c.c_void_p
lib.jsc_value_to_string.argtypes = [c.c_void_p]
lib.jsc_value_to_string.restype = c.c_char_p
ctx = lib.jsc_context_new()
script = "const window = {};\n" + Path("tests/wasm.js").read_text() + "\nJSON.stringify(checkWasm())"
result = lib.jsc_context_evaluate(ctx, script.encode(), -1)
report = json.loads(lib.jsc_value_to_string(result))
print("JavaScriptCore", report)
assert report["execution"] and report["growth"] and report["typedArrays"]
