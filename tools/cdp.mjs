// Minimal CDP driver: node tools/cdp.mjs <jobs.json>
// jobs: [{url, width, height, scale?, steps?: [js strings], wait?: ms, out?: png path, evalOut?: js expr to print}]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const port = 9333 + Math.floor(Math.random() * 500);
const chrome = spawn('google-chrome', ['--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=' + port, '--user-data-dir=/tmp/cdp-prof-' + port, 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let ws;
for (let i = 0; i < 50; i++) { try { const t = await (await fetch('http://127.0.0.1:' + port + '/json')).json(); const p = t.find((x) => x.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); break; } } catch {} await sleep(200); }
await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const pend = new Map(); const errs = [];
ws.addEventListener('message', (m) => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } if (d.method === 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); if (d.method === 'Runtime.consoleAPICalled' && d.params.type === 'error') errs.push(JSON.stringify(d.params.args.map((a) => a.value))); });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Runtime.enable'); await send('Page.enable');
for (const j of jobs) {
  await send('Emulation.setDeviceMetricsOverride', { width: j.width, height: j.height, deviceScaleFactor: j.scale || 1, mobile: false });
  if (j.dark != null) await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: j.dark ? 'dark' : 'light' }] });
  await send('Page.navigate', { url: j.url }); await sleep(j.wait || 1200);
  for (const s of j.steps || []) { const r = await send('Runtime.evaluate', { expression: s, awaitPromise: true }); if (r.result?.exceptionDetails) errs.push('step: ' + r.result.exceptionDetails.exception?.description); await sleep(250); }
  if (j.evalOut) { const r = await send('Runtime.evaluate', { expression: j.evalOut, returnByValue: true }); console.log('EVAL', j.out || j.url, JSON.stringify(r.result?.result?.value)); }
  if (j.out) { const r = await send('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(j.out, Buffer.from(r.result.data, 'base64')); console.log('shot', j.out); }
}
console.log('ERRORS', JSON.stringify(errs));
ws.close(); chrome.kill('SIGKILL');
process.exit(0);
