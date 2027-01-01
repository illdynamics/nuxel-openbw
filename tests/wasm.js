// Original module exporting answer() = 42. Run with Node or the local fixture.
function checkWasm() {
  const module = new WebAssembly.Module(new Uint8Array([
    0,97,115,109,1,0,0,0,1,5,1,96,0,1,127,3,2,1,0,
    7,10,1,6,97,110,115,119,101,114,0,0,10,6,1,4,0,65,42,11
  ]));
  const memory = new WebAssembly.Memory({initial:1, maximum:2});
  new Uint8Array(memory.buffer)[1] = 17;
  if (new WebAssembly.Instance(module).exports.answer() !== 42 ||
      memory.grow(1) !== 1 || new Uint8Array(memory.buffer)[1] !== 17)
    throw Error("Wasm execution or memory growth failed");
  const simd = WebAssembly.validate(new Uint8Array([
    0,97,115,109,1,0,0,0,1,5,1,96,0,1,123,3,2,1,0,
    10,22,1,20,0,253,12,...Array(16).fill(0),11
  ]));
  return {execution:true, growth:true, typedArrays:true, simd, jit:"UNKNOWN"};
}
if (typeof window === "undefined") console.log(checkWasm());
