// Opens every built page in headless Chrome at phone, in-between and desktop
// widths and reports three defects: a page that scrolls sideways, a diagram or
// chart that does not fit inside its figure, and one that runs into its caption.
// Wide tables may scroll inside their own box. Needs Node 22.23.4 or newer and a local Chrome (set CHROME_PATH if it is elsewhere).
//
//   npm run build && npm run check:layout
//   npm run check:layout -- data-ai/paper-     only pages whose path contains this
import { spawn } from 'node:child_process';
import { createReadStream, existsSync, mkdtempSync, readdirSync, rmSync, statSync } from 'node:fs';
import { createServer } from 'node:http';
import { tmpdir } from 'node:os';
import { extname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const WIDTHS = [360, 700, 900, 1280];
const dist = fileURLToPath(new URL('../dist', import.meta.url));
const chromePath = process.env.CHROME_PATH ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const filter = process.argv[2] ?? '';

if (!existsSync(dist)) fail('No dist folder. Run "npm run build" first.');
if (!existsSync(chromePath)) fail(`Chrome not found at ${chromePath}. Set CHROME_PATH.`);

function fail(message) {
  console.error(message);
  process.exit(2);
}

const pages = readdirSync(dist, { recursive: true })
  .filter((f) => f.endsWith('index.html') || f === '404.html')
  .map((f) => (f === '404.html' ? '/404.html' : '/' + relative(dist, join(dist, f, '..')).replaceAll('\\', '/')))
  .filter((p) => p.includes(filter))
  .sort();
if (!pages.length) fail(`No built page matches "${filter}".`);

const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.png': 'image/png' };
const server = createServer((request, response) => {
  let file = join(dist, decodeURIComponent(request.url.split('?')[0]));
  if (existsSync(file) && statSync(file).isDirectory()) file = join(file, 'index.html');
  if (!file.startsWith(dist) || !existsSync(file)) {
    response.statusCode = 404;
    return response.end();
  }
  response.setHeader('content-type', types[extname(file)] ?? 'application/octet-stream');
  createReadStream(file).pipe(response);
});
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const base = `http://127.0.0.1:${server.address().port}`;

// Runs inside the page. Returns one line for each problem found.
async function inspect() {
  await document.fonts.ready;
  const problems = [];
  const width = document.documentElement.clientWidth;
  const name = (el) => `${el.tagName.toLowerCase()}.${[...el.classList].join('.')} "${el.textContent.trim().replace(/\s+/g, ' ').slice(0, 40)}"`;
  if (document.documentElement.scrollWidth > width + 1) {
    const scrolls = (el) => {
      for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
        if (getComputedStyle(p).overflowX !== 'visible') return true;
      }
      return false;
    };
    const culprit = [...document.querySelectorAll('body *')].find((el) => el.getBoundingClientRect().right > width + 1 && !scrolls(el));
    problems.push(`page scrolls sideways (${document.documentElement.scrollWidth} px wide)${culprit ? ': ' + name(culprit) : ''}`);
  }
  // Whether the text or boxes inside an element are wider than the element.
  // Labels placed outside their anchor on purpose (absolutely positioned, or
  // pulled out with a negative margin) do not count; the figure frame check
  // still applies to them.
  const spills = (el) => {
    if (el.tagName === 'svg') return false;
    const style = getComputedStyle(el);
    if (style.overflowX !== 'visible') return el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 1;
    if (style.display === 'inline') return false;
    const box = el.getBoundingClientRect();
    return [...el.childNodes].some((child) => {
      let rects = [];
      if (child.nodeType === Node.TEXT_NODE) {
        const range = document.createRange();
        range.selectNodeContents(child);
        rects = [...range.getClientRects()];
      } else if (child.nodeType === Node.ELEMENT_NODE && !child.classList.contains('arrow')) {
        const own = getComputedStyle(child);
        const placed = own.position === 'absolute' || parseFloat(own.marginLeft) < 0 || parseFloat(own.marginRight) < 0;
        if (!placed) rects = [child.getBoundingClientRect()];
      }
      return rects.some((r) => r.width && (r.right > box.right + 1 || r.left < box.left - 1));
    });
  };
  const overlap = (a, b) => a.bottom > b.top + 1 && a.top < b.bottom - 1 && a.right > b.left + 1 && a.left < b.right - 1;
  for (const figure of document.querySelectorAll('.prose figure')) {
    const frame = figure.getBoundingClientRect();
    const caption = figure.querySelector('figcaption');
    for (const el of figure.querySelectorAll('*')) {
      // Arrow heads are drawn outside their 2 px line on purpose; SVG shapes are
      // measured by the svg element that holds them.
      if (el.classList.contains('arrow') || (el instanceof SVGElement && el.tagName !== 'svg')) continue;
      const box = el.getBoundingClientRect();
      if (!box.width) continue;
      if (box.right > frame.right + 1 || box.left < frame.left - 1 || spills(el)) {
        problems.push(`figure does not fit: ${name(el)}`);
        break;
      }
      if (caption && el !== caption && !caption.contains(el) && !el.contains(caption) && overlap(box, caption.getBoundingClientRect())) {
        problems.push(`figure runs into its caption: ${name(el)}`);
        break;
      }
    }
  }
  return problems;
}

const profile = mkdtempSync(join(tmpdir(), 'check-layout-'));
const chrome = spawn(chromePath, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`, '--no-first-run', 'about:blank']);
const endpoint = await new Promise((resolve, reject) => {
  const timer = setTimeout(() => reject(new Error('Chrome did not start within 30 seconds')), 30_000);
  chrome.stderr.on('data', (data) => {
    const found = String(data).match(/ws:\/\/\S+/);
    if (found) {
      clearTimeout(timer);
      resolve(found[0]);
    }
  });
});

const socket = new WebSocket(endpoint);
await new Promise((resolve) => (socket.onopen = resolve));
const replies = new Map();
let nextId = 0;
let loaded = () => {};
socket.onmessage = (event) => {
  const message = JSON.parse(event.data);
  if (message.id) {
    replies.get(message.id)(message);
    replies.delete(message.id);
  } else if (message.method === 'Page.loadEventFired') {
    loaded();
  }
};
const send = (method, params = {}, sessionId) =>
  new Promise((resolve, reject) => {
    const id = ++nextId;
    replies.set(id, (m) => (m.error ? reject(new Error(`${method}: ${m.error.message}`)) : resolve(m.result)));
    socket.send(JSON.stringify({ id, method, params, sessionId }));
  });

const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
await send('Page.enable', {}, sessionId);

let found = 0;
for (const width of WIDTHS) {
  await send('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: width < 500 }, sessionId);
  for (const page of pages) {
    const load = new Promise((resolve) => (loaded = resolve));
    await send('Page.navigate', { url: base + page }, sessionId);
    await load;
    const { result } = await send('Runtime.evaluate', { expression: `(${inspect})()`, awaitPromise: true, returnByValue: true }, sessionId);
    for (const problem of result.value) {
      found++;
      console.log(`${width}px ${page}  ${problem}`);
    }
  }
}

console.log(`${pages.length} pages at ${WIDTHS.join(', ')} px: ${found} problems`);
socket.close();
const closed = new Promise((resolve) => chrome.once('exit', resolve));
chrome.kill();
await closed;
// Cleaning up the temporary profile is best effort: Chrome can still be writing
// to it for a moment, and that must not fail a check that already passed.
try {
  rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
} catch {}
server.close();
process.exit(found ? 1 : 0);
