/**
 * scrape_blocked.js — Two-pass scraper for bot-protected landing pages
 *
 * Pass 1: playwright-extra + stealth plugin (bypasses Cloudflare Bot Fight Mode)
 * Pass 2: Wayback Machine API (archived HTML, no bot protection)
 *
 * Targets: companies in yc_companies/ with pages_visited === 0 and a known website.
 */

const { chromium } = require('playwright-extra');
const stealth = require('puppeteer-extra-plugin-stealth');
chromium.use(stealth());

const fs   = require('fs');
const path = require('path');
const yaml = require('js-yaml');
const https = require('https');
const http  = require('http');
const { URL } = require('url');

// ── Config ────────────────────────────────────────────────────────────────────
const DIR         = path.join(__dirname, 'yc_companies');
const LOG_FILE    = path.join(__dirname, 'scrape_blocked_log.txt');
const PROG_FILE   = path.join(__dirname, 'scrape_blocked_progress.json');
const CONCURRENCY = 8;
const STEALTH_TIMEOUT  = 15000;
const STEALTH_WAIT_MS  = 1200;
const WAYBACK_TIMEOUT  = 12000;

// Cloudflare challenge page markers
const CF_MARKERS = [
  'just a moment', 'attention required', 'access denied',
  'enable javascript', 'checking your browser', 'ddos protection',
  'ray id:', 'cloudflare', 'please wait', 'one moment',
];

// ── Logging ───────────────────────────────────────────────────────────────────
function log(msg) {
  const line = `[${new Date().toISOString().slice(0,19).replace('T',' ')}] ${msg}`;
  console.log(line);
  try { fs.appendFileSync(LOG_FILE, line + '\n'); } catch (_) {}
}

// ── Progress ──────────────────────────────────────────────────────────────────
let prog = { stealth: [], wayback: [], failed: [] };
function loadProg() { try { prog = JSON.parse(fs.readFileSync(PROG_FILE,'utf8')); } catch(_) {} }
function saveProg() { try { fs.writeFileSync(PROG_FILE, JSON.stringify(prog,null,2)); } catch(_) {} }

// ── Targets ───────────────────────────────────────────────────────────────────
function getTargets() {
  const doneSet = new Set([...prog.stealth, ...prog.wayback, ...prog.failed]);
  return fs.readdirSync(DIR)
    .filter(slug => {
      if (doneSet.has(slug)) return false;
      const p = path.join(DIR, slug, 'crawl_summary.yaml');
      if (!fs.existsSync(p)) return false;
      try {
        const s = yaml.load(fs.readFileSync(p,'utf8'));
        return s.pages_visited === 0 && s.website && s.skipped !== 'no website';
      } catch(_) { return false; }
    })
    .map(slug => {
      const s = yaml.load(fs.readFileSync(path.join(DIR,slug,'crawl_summary.yaml'),'utf8'));
      // Strip UTM/tracking params from URL
      let cleanUrl = s.website;
      try { const u = new URL(s.website); ['utm_source','utm_medium','utm_campaign','utm_id','utm_content','utm_term','ref','source','from'].forEach(p=>u.searchParams.delete(p)); cleanUrl = u.href; } catch(_) {}
      return { slug, website: cleanUrl };
    });
}

// ── HTTP helpers ──────────────────────────────────────────────────────────────
function fetchText(url, timeout = WAYBACK_TIMEOUT) {
  return new Promise((resolve) => {
    try {
      const mod = url.startsWith('https') ? https : http;
      const req = mod.get(url, { timeout, headers: { 'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1)' } }, res => {
        if (res.statusCode === 301 || res.statusCode === 302) {
          const loc = res.headers.location;
          if (loc) return fetchText(loc.startsWith('http') ? loc : new URL(loc, url).href, timeout).then(resolve);
        }
        if (res.statusCode !== 200) return resolve(null);
        let d = ''; res.setEncoding('utf8');
        res.on('data', c => { d += c; if (d.length > 500000) { req.destroy(); resolve(d); } });
        res.on('end', () => resolve(d));
      });
      req.on('error', () => resolve(null));
      req.on('timeout', () => { req.destroy(); resolve(null); });
    } catch(_) { resolve(null); }
  });
}

function fetchJSON(url) {
  return fetchText(url, 8000).then(t => { try { return JSON.parse(t); } catch(_) { return null; } });
}

// ── Content extractor (runs in browser context) ───────────────────────────────
const EXTRACT_FN = () => {
  const title    = document.title || '';
  const metaDesc = document.querySelector('meta[name="description"]')?.content || '';
  const ogDesc   = document.querySelector('meta[property="og:description"]')?.content || '';
  const main     = document.querySelector('main,[role=main],article,#content,.content,#home,section') || document.body;

  const headings = Array.from(main.querySelectorAll('h1,h2,h3'))
    .map(h => h.innerText.trim()).filter(t => t.length > 1 && t.length < 200).slice(0, 12);

  const paras = Array.from(main.querySelectorAll('p'))
    .map(p => p.innerText.trim()).filter(t => t.length > 30 && t.length < 800).slice(0, 15);

  const hero = document.querySelector('[class*="hero"],[class*="banner"],[class*="headline"]');
  const heroText = hero ? hero.innerText.trim().slice(0, 400) : '';

  return { title, metaDesc: metaDesc || ogDesc, headings, paras, heroText };
};

// ── Markdown builder ──────────────────────────────────────────────────────────
function toMarkdown(data, url, source, snapshotUrl) {
  const lines = [`# ${(data.title || 'Untitled').trim()}`,''];
  lines.push(`**URL:** ${url}`);
  if (source === 'wayback') lines.push(`**Archived:** ${snapshotUrl}`);
  if (data.metaDesc) lines.push(`**Description:** ${data.metaDesc}`);
  lines.push('','---','');

  if (data.heroText && data.heroText.length > 20) {
    lines.push('## Hero', '', data.heroText, '');
  }

  const seen = new Set();
  for (const h of (data.headings || [])) {
    if (!seen.has(h)) { lines.push(`## ${h}`, ''); seen.add(h); }
  }
  for (const p of (data.paras || [])) {
    lines.push(p, '');
  }

  return lines.join('\n');
}

// ── Update crawl_summary ──────────────────────────────────────────────────────
function updateSummary(slug, url, source, snapshotUrl) {
  const sumPath = path.join(DIR, slug, 'crawl_summary.yaml');
  try {
    const s = yaml.load(fs.readFileSync(sumPath,'utf8'));
    s.pages_visited = 1;
    s.pages = [{ url, route: '/', file: 'index.md', status: 'success', source, snapshotUrl: snapshotUrl || null }];
    fs.writeFileSync(sumPath, yaml.dump(s, { lineWidth: 120, noRefs: true }), 'utf8');
  } catch(_) {}
}

// ── Pass 1: Stealth Playwright ────────────────────────────────────────────────
async function tryStealthPlaywright(page, url) {
  try {
    try {
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: STEALTH_TIMEOUT });
    } catch (gotoErr) {
      if (gotoErr.message.includes('interrupted by another navigation')) {
        await page.waitForLoadState('domcontentloaded', { timeout: 10000 }).catch(()=>{});
      } else throw gotoErr;
    }
    await page.waitForTimeout(STEALTH_WAIT_MS);

    // Check if we're on a Cloudflare challenge page
    const bodyText = await page.evaluate(() => document.body?.innerText?.toLowerCase() || '');
    if (CF_MARKERS.some(m => bodyText.includes(m)) && bodyText.length < 3000) return null;

    const title = await page.title();
    if (CF_MARKERS.some(m => title.toLowerCase().includes(m))) return null;

    // Check for meaningful content
    const charCount = bodyText.length;
    if (charCount < 100) return null;

    return await page.evaluate(EXTRACT_FN);
  } catch (_) { return null; }
}

// ── Pass 2: Wayback Machine ───────────────────────────────────────────────────
async function tryWayback(website) {
  try {
    // Query Wayback CDX API for the most recent snapshot
    const cdxUrl = `https://archive.org/wayback/available?url=${encodeURIComponent(website)}`;
    const data = await fetchJSON(cdxUrl);
    const closest = data?.archived_snapshots?.closest;
    if (!closest?.available || !closest?.url) return null;

    const snapshotUrl = closest.url;
    const html = await fetchText(snapshotUrl);
    if (!html || html.length < 500) return null;

    // Strip Wayback toolbar injection (first ~2000 chars)
    const bodyStart = html.indexOf('<body');
    const workHtml = bodyStart > 0 ? html.slice(bodyStart) : html;

    // Extract title
    const titleMatch = html.match(/<title[^>]*>([\s\S]{0,200}?)<\/title>/i);
    const title = titleMatch ? titleMatch[1].replace(/\s+/g,' ').trim() : '';

    // Strip Wayback-injected banner text
    const cleanTitle = title.replace(/^[^|]*\|\s*/, ''); // remove "Web Archive | OriginalTitle"

    // Meta description
    const metaMatch = html.match(/<meta[^>]+name=["']description["'][^>]+content=["']([^"']{0,400})["']/i)
                   || html.match(/<meta[^>]+content=["']([^"']{0,400})["'][^>]+name=["']description["']/i);
    const metaDesc = metaMatch ? metaMatch[1].trim() : '';

    // Headings (strip HTML tags)
    const headings = [...workHtml.matchAll(/<h[123][^>]*>([\s\S]{1,200}?)<\/h[123]>/gi)]
      .map(m => m[1].replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim())
      .filter(t => t.length > 2 && t.length < 200 && !t.toLowerCase().includes('wayback'))
      .slice(0, 12);

    // Paragraphs
    const paras = [...workHtml.matchAll(/<p[^>]*>([\s\S]{30,600}?)<\/p>/gi)]
      .map(m => m[1].replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim())
      .filter(t => t.length > 30 && !t.toLowerCase().includes('wayback machine') && !t.toLowerCase().includes('archive.org'))
      .slice(0, 15);

    if (headings.length === 0 && paras.length === 0) return null;

    return { title: cleanTitle || title, metaDesc, headings, paras, heroText: '' };
  } catch (_) { return null; }
}

// ── Worker ────────────────────────────────────────────────────────────────────
async function worker(page, queue, startTime) {
  while (queue.length > 0) {
    const item = queue.shift();
    if (!item) break;
    const { slug, website } = item;
    const compDir = path.join(DIR, slug);

    // Clear page state
    try { await page.goto('about:blank', { timeout: 3000 }); } catch(_) {}

    // Pass 1: Stealth Playwright
    let result = await tryStealthPlaywright(page, website);
    let source = 'stealth';

    // Pass 2: Wayback Machine
    let snapshotUrl = null;
    if (!result) {
      const wb = await tryWayback(website);
      if (wb) {
        // get snapshot URL for attribution
        try {
          const d = await fetchJSON(`https://archive.org/wayback/available?url=${encodeURIComponent(website)}`);
          snapshotUrl = d?.archived_snapshots?.closest?.url || null;
        } catch(_) {}
        result = wb;
        source = 'wayback';
      }
    }

    if (result) {
      const md = toMarkdown(result, website, source, snapshotUrl);
      fs.writeFileSync(path.join(compDir, 'index.md'), md, 'utf8');
      updateSummary(slug, website, source, snapshotUrl);
      if (source === 'stealth') prog.stealth.push(slug);
      else prog.wayback.push(slug);
    } else {
      prog.failed.push(slug);
    }

    saveProg();

    const total = prog.stealth.length + prog.wayback.length + prog.failed.length;
    const elapsed = (Date.now() - startTime) / 1000;
    const rate = total / elapsed;
    const remaining = queue.length;
    const eta = rate > 0 ? Math.round(remaining / rate) : '?';
    const icon = result ? (source === 'stealth' ? '🟢' : '🟡') : '🔴';
    log(`${icon} [${source||'failed'}] ${slug} | stealth=${prog.stealth.length} wayback=${prog.wayback.length} fail=${prog.failed.length} | ${rate.toFixed(2)}/s ~${eta}s ETA`);
  }
}

// ── Main ──────────────────────────────────────────────────────────────────────
async function main() {
  loadProg();
  const targets = getTargets();
  log(`=== scrape_blocked starting ===`);
  log(`Targets: ${targets.length} | Already done — stealth:${prog.stealth.length} wayback:${prog.wayback.length} failed:${prog.failed.length}`);

  if (targets.length === 0) {
    log('Nothing to do!');
    printReport();
    return;
  }

  const browser = await chromium.launch({ headless: true });
  const pages = [];
  for (let i = 0; i < Math.min(CONCURRENCY, targets.length); i++) {
    const ctx = await browser.newContext({
      userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
      viewport: { width: 1280, height: 900 },
      ignoreHTTPSErrors: true,
    });
    const p = await ctx.newPage();
    await p.route('**/*', route => {
      const rt = route.request().resourceType();
      if (['font','media'].includes(rt)) return route.abort();
      return route.continue();
    });
    pages.push(p);
  }

  const queue = [...targets];
  const startTime = Date.now();
  await Promise.all(pages.map(p => worker(p, queue, startTime)));

  await browser.close();
  saveProg();
  printReport();
}

function printReport() {
  log('\n========== scrape_blocked REPORT ==========');
  log(`Stealth success:  ${prog.stealth.length}`);
  log(`Wayback success:  ${prog.wayback.length}`);
  log(`Both failed:      ${prog.failed.length}`);
  log(`Total recovered:  ${prog.stealth.length + prog.wayback.length}`);
  log('===========================================');
}

main().catch(err => { log(`FATAL: ${err.message}`); process.exit(1); });
