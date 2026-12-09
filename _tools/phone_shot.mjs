// Phone-width screenshots (headless Chrome cannot make a window narrower than ~500px; this sets the viewport through DevTools).
// node _tools/phone_shot.mjs <out.png> <url> [w=390] [h=844] [js to run before the shot, may return a promise]
import { spawn } from "node:child_process";
const [out, url, w = "390", h = "844", js = ""] = process.argv.slice(2);
const port = 9333 + Math.floor(Math.random() * 500);
const ch = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", ["--headless=new", "--disable-gpu", "--hide-scrollbars", `--remote-debugging-port=${port}`, `--user-data-dir=${(await import("node:os")).tmpdir()}/cdp-${port}`, "about:blank"], { stdio: "ignore" });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws; for (let i = 0; i < 50; i++) { try { const t = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); const p = t.find(x => x.type === "page"); if (p) { ws = p.webSocketDebuggerUrl; break; } } catch {} await sleep(200); }
const s = new WebSocket(ws); await new Promise(r => s.onopen = r);
let id = 0; const pend = {}; s.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
const call = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; s.send(JSON.stringify({ id: i, method, params })); });
await call("Emulation.setDeviceMetricsOverride", { width: +w, height: +h, deviceScaleFactor: 2, mobile: +w < 700 });
await call("Page.enable");
await call("Page.navigate", { url });
await sleep(3500);
if (js) { await call("Runtime.evaluate", { expression: js, awaitPromise: true }); await sleep(1800); }
const r = await call("Page.captureScreenshot", { format: "png" });
(await import("node:fs")).writeFileSync(out, Buffer.from(r.result.data, "base64"));
s.close(); ch.kill(); process.exit(0);
