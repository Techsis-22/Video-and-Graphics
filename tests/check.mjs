// Opens the site in headless Chrome and checks it. Usage: node tests/check.mjs <screenshot folder> [live address]
import { spawn } from 'node:child_process'; import { createServer } from 'node:http'; import { mkdirSync, writeFileSync, mkdtempSync, readFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os'; import { join, resolve, extname } from 'node:path';
const out = resolve(process.argv[2]); mkdirSync(out, { recursive: true });
const root = resolve(import.meta.dirname, '../site'), kinds = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.mp4': 'video/mp4', '.woff2': 'font/woff2', '.pdf': 'application/pdf', '.png': 'image/png' };
const server = createServer((q, r) => { let p = join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (p.endsWith('\\') || p.endsWith('/')) p += 'index.html';
  if (!existsSync(p)) { r.writeHead(404); return r.end(); } const b = readFileSync(p), h = { 'content-type': kinds[extname(p)] || 'text/plain', 'accept-ranges': 'bytes' }, m = /bytes=(\d+)-(\d*)/.exec(q.headers.range || '');
  if (m) { const a = +m[1], z = m[2] ? +m[2] : b.length - 1; r.writeHead(206, { ...h, 'content-range': `bytes ${a}-${z}/${b.length}`, 'content-length': z - a + 1 }); return r.end(b.subarray(a, z + 1)); } r.writeHead(200, h); r.end(b); });
await new Promise(r => server.listen(0, r)); const url = process.argv[3] || `http://localhost:${server.address().port}/`;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--remote-debugging-port=0', '--no-first-run', '--hide-scrollbars', '--mute-audio', '--autoplay-policy=no-user-gesture-required', '--user-data-dir=' + mkdtempSync(join(tmpdir(), 'vg-')), 'about:blank']);
const ws = await new Promise((ok, no) => { let b = ''; chrome.stderr.on('data', d => { b += d; const m = b.match(/ws:\/\/\S+/); if (m) ok(m[0]); }); setTimeout(() => no(Error('Chrome did not start')), 20000); });
const sock = new WebSocket(ws); await new Promise(r => sock.onopen = r); let id = 0, session, fails = 0, passes = 0; const wait = new Map(), problems = [];
sock.onmessage = e => { const m = JSON.parse(e.data); if (m.id) wait.get(m.id)(m); else if (m.method === 'Runtime.exceptionThrown') problems.push(m.params.exceptionDetails.exception?.description); else if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') problems.push(m.params.entry.text + ' ' + m.params.entry.url); };
const cmd = (method, params = {}) => new Promise((ok, no) => { const n = ++id; wait.set(n, m => m.error ? no(Error(method + ' ' + m.error.message)) : ok(m.result)); sock.send(JSON.stringify({ id: n, method, params, sessionId: session })); });
const nap = ms => new Promise(r => setTimeout(r, ms)), check = (n, ok, got) => { ok ? passes++ : (fails++, console.log('FAIL', n, got ?? '')); };
const js = async x => { const r = await cmd('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true, userGesture: true }); if (r.exceptionDetails) throw Error(x + ' ' + r.exceptionDetails.exception.description); return r.result.value; };
const until = async x => { for (let i = 0; i < 60; i++) { if (await js(x)) return true; await nap(150); } return false; };
try {
  const { targetId } = await cmd('Target.createTarget', { url: 'about:blank' }); session = (await cmd('Target.attachToTarget', { targetId, flatten: true })).sessionId; for (const d of ['Page', 'Runtime', 'Log']) await cmd(d + '.enable');
  for (const [w, h] of [[1440, 900], [1920, 1080], [1024, 768], [768, 1024], [390, 844], [320, 640]]) {
    await cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 600 }); await cmd('Page.navigate', { url }); await nap(900); await js('document.fonts.ready.then(()=>1)');
    await js("document.querySelectorAll('img').forEach(i=>i.loading='eager');Promise.all([...document.images].map(i=>i.decode().catch(()=>0))).then(()=>1)");
    const bad = await js(`(()=>{const r=[];if(document.documentElement.scrollWidth>innerWidth)r.push('sideways '+document.documentElement.scrollWidth);
      document.querySelectorAll('a,button').forEach(e=>{const b=e.getBoundingClientRect();if(!e.closest('p:not(.go)')&&b.width&&!e.matches('.skip')&&(b.height<40||b.width<40))r.push('small '+e.textContent.slice(0,20)+' '+b.width+'x'+b.height)});
      const lum=c=>{const v=c.map(x=>(x/=255)<=.03928?x/12.92:((x+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]},rgb=s=>s.match(/[\\d.]+/g).map(Number);
      document.querySelectorAll('body *').forEach(e=>{if(!e.getClientRects().length||e.closest('.vh,script')||![...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim()))return;let p=e,bg;while(p){const c=rgb(getComputedStyle(p).backgroundColor);if(c[3]!==0){bg=c;break}p=p.parentElement}const f=lum(rgb(getComputedStyle(e).color).slice(0,3)),g=lum((bg||[255,255,255]).slice(0,3)),k=(Math.max(f,g)+.05)/(Math.min(f,g)+.05);if(k<4.5)r.push('contrast '+k.toFixed(2)+' '+e.textContent.slice(0,20));const b=e.getBoundingClientRect();if(b.right>innerWidth+1&&!e.closest('.strip'))r.push('off edge '+e.textContent.slice(0,20))});
      document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth)r.push('no picture '+i.src)});return [...new Set(r)]})()`); check(w + ' layout', !bad.length, bad.join(' | '));
    writeFileSync(join(out, w + '-top.png'), Buffer.from((await cmd('Page.captureScreenshot')).data, 'base64'));
    if ([1440, 768, 390].includes(w)) { const H = await js('document.documentElement.scrollHeight'); writeFileSync(join(out, w + '-all.png'), Buffer.from((await cmd('Page.captureScreenshot', { captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: H, scale: w > 600 ? .6 : .6 } })).data, 'base64')); }
  }
  await cmd('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false }); await cmd('Page.navigate', { url }); await nap(800);
  check('wall plays', await until("wall.currentTime>.2")); await js("still.click()"); check('wall pauses', await js("wall.paused&&still.textContent==='Play'")); await js("still.click()"); check('wall plays again', await until("!wall.paused"));
  for (const [v, n] of [['beloxxi', 4], ['first-sip', 5], ['kolas-kitchen', 3]]) { const at = await js(`(()=>{const b=document.querySelectorAll('[data-video=v-${v}]')[${n}];b.click();return +b.dataset.at})()`);
    check(v + ' jumps', await until(`(()=>{const x=document.getElementById('v-${v}');return x.currentTime>=${at}&&x.currentTime<${at}+2.5&&!x.paused})()`), await js(`document.getElementById('v-${v}').currentTime`));
    check(v + ' scene marked', await until(`document.querySelectorAll('[data-video=v-${v}]')[${n}].hasAttribute('aria-current')`)); check('one at a time', await js("[...document.querySelectorAll('video[controls]')].filter(x=>!x.paused).length") === 1); }
  await js("document.getElementById('v-weekend-jollof').play()"); check('jollof plays', await until("document.getElementById('v-weekend-jollof').currentTime>.2"));
  await js("scrollTo(0,document.body.scrollHeight)"); check('wall stops off screen', await until("wall.paused"));
  const files = await js("Promise.all([...new Set([...document.querySelectorAll('[src],[href],[poster]')].flatMap(e=>[e.src,e.href,e.poster]).filter(u=>u&&u.startsWith(location.origin)))].map(u=>fetch(u).then(r=>[u,r.status]))).then(l=>({n:l.length,bad:l.filter(x=>x[1]!==200)}))"); check('files', !files.bad.length, JSON.stringify(files.bad)); console.log('own files checked', files.n);
  check('hash targets', await js("[...document.querySelectorAll('a[href^=\"#\"]')].every(a=>document.querySelector(a.getAttribute('href')))"));
  await cmd('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }); await cmd('Page.navigate', { url }); await nap(900); check('less motion respected', await js("wall.paused&&still.textContent==='Play'"));
  check('no errors', !problems.length, problems.join('\n'));
} catch (e) { fails++; console.log(e); } finally { console.log(passes, 'passed', fails, 'failed'); chrome.kill(); server.close(); setTimeout(() => process.exit(fails ? 1 : 0), 300); }
