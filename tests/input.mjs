// Browser-side behaviour of the local test pad only. Never open the game.
import assert from "node:assert/strict";
import {chromium} from "playwright-core";

const browser = await chromium.launch({channel: "chrome", chromiumSandbox: true});
try {
  const page = await browser.newPage();
  await page.route(/^https?:/, route => route.abort());
  await page.goto(new URL("./fixture.html", import.meta.url).href);
  const read = async () => JSON.parse(await page.locator("#report").innerText());
  for (const [width, height] of [[1280,720],[1920,1080],[2560,1440],[1520,720]]) {
    await page.setViewportSize({width,height});
    await page.waitForFunction(w => JSON.parse(document.querySelector("#report").textContent).viewport[0] === w, width);
    assert.deepEqual((await read()).viewport.slice(0,2), [width,height]);
  }
  const pad = page.locator("#pad");
  await pad.dblclick();
  await pad.click({button:"right"});
  await pad.press("Control+1");
  await pad.press("ArrowRight");
  await pad.hover();
  await page.mouse.down();
  await page.mouse.move(160,280,{steps:10});
  await page.mouse.up();
  await pad.hover();
  await page.mouse.wheel(0,60);
  await page.waitForFunction(() => JSON.parse(document.querySelector("#report").textContent).events.wheel);
  const data = await read();
  for (const name of ["focus","keydown","keyup","mousedown","mouseup","dblclick","contextmenu","mousemove","wheel"])
    assert.ok(data.events[name], name);
  assert.ok(data.wasm.execution && data.fullscreen && data.pointerLock && data.audio);
  await page.locator("#audio").click();
  await page.waitForFunction(() => JSON.parse(document.querySelector("#report").textContent).audioState === "running");
  await page.locator("#full").click();
  await page.waitForFunction(() => !!document.fullscreenElement);
  await page.evaluate(() => document.exitFullscreen());
  await page.locator("#lock").click();
  await page.waitForFunction(() => !!document.pointerLockElement);
  await page.evaluate(() => document.exitPointerLock());
  console.log("Local desktop browser fixture", await read());
} finally {
  await browser.close();
}
