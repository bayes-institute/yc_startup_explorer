/**
 * YC Active Company Website Crawler  v2 — queue-based workers
 *
 * For each Active/Public YC company:
 *   1. Create yc_companies/<slug>/ folder
 *   2. Copy company.yaml from yc_company_yamls/
 *   3. Crawl homepage + linked public pages (up to MAX_PAGES)
 *   4. Extract content as Markdown (route-based filenames)
 *   5. Download key images in parallel to images/
 *   6. Write crawl_summary.yaml
 *
 * Workers pull from a shared queue so fast workers never idle waiting
 * for a slow batch-mate.
 */

const { chromium } = require('playwright');
const fs   = require('fs');
const path = require('path');
const yaml = require('js-yaml');
const http = require('http');
const https = require('https');
const { URL } = require('url');
const TurndownService = require('turndown');

// ── Config ────────────────────────────────────────────────────────────────────
const CSV_FILE      = path.join(__dirname, 'yc_companies.csv');
const YAML_DIR      = path.join(__dirname, 'yc_company_yamls');
const OUT_DIR       = path.join(__dirname, 'yc_companies');
const PROGRESS_FILE = path.join(__dirname, 'crawl_progress.json');
const LOG_FILE      = path.join(__dirname, 'crawl_sites_log.txt');

const CONCURRENCY     = 10;   // concurrent browser pages
const MAX_PAGES       = 6;    // max pages per company (incl. homepage)
const MAX_IMAGES      = 8;    // max images per company
const PAGE_TIMEOUT_MS = 10000;// per-page navigation timeout (shorter = fast-fail for blocked/dead sites)
const CONTENT_WAIT_MS = 800;  // brief pause after domcontentloaded for lazy content
const NAV_PAUSE_MS    = 400;  // pause between pages within a site
const PROGRESS_SAVE_N = 20;   // save progress every N companies
const ACTIVE_STATUSES = new Set(['Active', 'Public']);

// Nav links to prioritise
const NAV_PRIORITY = [
  'product','features','feature','platform','solution','use-case','usecase',
  'pricing','price','about','story','overview','tour','how','why',
  'customer','case','faq','enterprise','security','demo','integration',
];

// Keywords in href → skip that link
const SKIP_KW = [
  'login','signin','sign-in','logout','signup','sign-up','register',
  'terms','privacy','cookie','legal','admin','dashboard','console',
  'portal','account','changelog','jobs','careers','help','support',
  'contact','download','press','media','investor','newsletter',
  'unsubscribe','handbook','docs/','doc/','api/','reference/',
  'trash','merch','store/','shop/','forum','community/',
  'twitter.com','linkedin.com','facebook.com','github.com','youtube.com',
  'instagram.com','x.com','discord.com','slack.com',
];

// ── Logging ───────────────────────────────────────────────────────────────────
function log(msg) {
  const line = `[${new Date().toISOString().replace('T',' ').slice(0,19)}] ${msg}`;
  console.log(line);
  try { fs.appendFileSync(LOG_FILE, line + '\n'); } catch(_) {}
}

// ── CSV reader ────────────────────────────────────────────────────────────────
function readCSV(file) {
  const lines = fs.readFileSync(file, 'utf8').split('\n');
  const headers = lines[0].split(',').map(h => h.replace(/^"|"$/g,'').trim());
  return lines.slice(1).filter(l => l.trim()).map(line => {
    const cols = [];
    let cur = '', inQ = false;
    for (const ch of line) {
      if (ch === '"') inQ = !inQ;
      else if (ch === ',' && !inQ) { cols.push(cur); cur = ''; }
      else cur += ch;
    }
    cols.push(cur);
    const row = {};
    headers.forEach((h, i) => row[h] = (cols[i] || '').trim());
    return row;
  });
}

// ── Progress ──────────────────────────────────────────────────────────────────
let progress = { done: [], failed: [] };
let progressDirty = 0;

function loadProgress() {
  try { progress = JSON.parse(fs.readFileSync(PROGRESS_FILE,'utf8')); }
  catch (_) { progress = { done: [], failed: [] }; }
}
function saveProgress(force = false) {
  progressDirty++;
  if (force || progressDirty >= PROGRESS_SAVE_N) {
    try { fs.writeFileSync(PROGRESS_FILE, JSON.stringify(progress, null, 2)); }
    catch(_) {}
    progressDirty = 0;
  }
}

// ── URL helpers ───────────────────────────────────────────────────────────────
function rootDomain(h) { return h.replace(/^www\./, ''); }

function isSameDomain(href, siteOrigin) {
  try {
    const u = new URL(href);
    const b = new URL(siteOrigin);
    const uh = rootDomain(u.hostname);
    const bh = rootDomain(b.hostname);
    return uh === bh || uh.endsWith('.'+bh) || bh.endsWith('.'+uh);
  } catch (_) { return false; }
}

function isSkippable(href) {
  const lower = href.toLowerCase();
  return SKIP_KW.some(kw => lower.includes(kw));
}

function navScore(href) {
  const lower = href.toLowerCase();
  return NAV_PRIORITY.filter(kw => lower.includes(kw)).length;
}

function normalizeUrl(href) {
  try {
    const u = new URL(href);
    u.hash = '';
    // Remove common tracking params
    ['utm_source','utm_medium','utm_campaign','utm_content','utm_term',
     'ref','source','from','via'].forEach(p => u.searchParams.delete(p));
    return u.href.replace(/\/$/, '') || u.href;
  } catch (_) { return null; }
}

function urlToRelFile(url) {
  try {
    const u = new URL(url);
    let p = u.pathname.replace(/\/$/, '') || '/index';
    if (p === '/') p = '/index';
    p = p.replace(/^\//, '').replace(/[<>:"|?*\\]/g, '_');
    return p + '.md';
  } catch (_) { return 'index.md'; }
}

// ── Image downloader (parallel) ───────────────────────────────────────────────
function downloadImage(src, dest) {
  return new Promise(resolve => {
    try {
      const proto = src.startsWith('https') ? https : http;
      const file = fs.createWriteStream(dest);
      const req = proto.get(src, { timeout: 8000, headers: { 'User-Agent': 'Mozilla/5.0' } }, res => {
        if (res.statusCode !== 200) { file.destroy(); fs.unlink(dest,()=>{}); return resolve(false); }
        const ct = res.headers['content-type'] || '';
        if (!ct.includes('image') && !ct.includes('svg')) { file.destroy(); fs.unlink(dest,()=>{}); return resolve(false); }
        res.pipe(file);
        file.on('finish', () => { file.close(); resolve(true); });
        file.on('error', () => { file.destroy(); resolve(false); });
      });
      req.on('error', () => { try{file.destroy();}catch(_){} try{fs.unlink(dest,()=>{});}catch(_){} resolve(false); });
      req.on('timeout', () => { req.destroy(); resolve(false); });
    } catch(_) { resolve(false); }
  });
}

function imageExt(src) {
  try {
    const p = new URL(src).pathname;
    const e = path.extname(p).toLowerCase();
    return ['.png','.jpg','.jpeg','.webp','.gif','.svg'].includes(e) ? e : '.jpg';
  } catch(_) { return '.jpg'; }
}

function imageName(src, idx) {
  try {
    const u = new URL(src);
    const ext = imageExt(src);
    const base = path.basename(u.pathname, path.extname(u.pathname)).replace(/[^a-z0-9_-]/gi,'_').slice(0,36);
    return `${String(idx+1).padStart(2,'0')}_${base}${ext}`;
  } catch(_) { return `img_${idx+1}.jpg`; }
}

// Download images in parallel, return those that succeeded
async function downloadImages(imgSrcs, imgDir, startIdx) {
  const tasks = imgSrcs.map((src, i) => {
    const fname = imageName(src, startIdx + i);
    const dest = path.join(imgDir, fname);
    return downloadImage(src, dest).then(ok => ok ? { fname, src } : null);
  });
  const results = await Promise.all(tasks);
  return results.filter(Boolean);
}

// ── Content extractor ─────────────────────────────────────────────────────────
// Runs inside the browser via page.evaluate()
const EXTRACT_FN = () => {
  const title    = document.title || '';
  const metaDesc = document.querySelector('meta[name="description"]')?.content || '';

  // Find main content
  const main = document.querySelector(
    'main,[role=main],article,#content,.content,#main,.main-content,#main-content'
  ) || document.body;

  // Build sections from headings + following siblings
  const sections = [];
  const headings = main.querySelectorAll('h1,h2,h3,h4');
  if (headings.length === 0) {
    const paras = Array.from(main.querySelectorAll('p'))
      .map(p => p.innerText.trim()).filter(t => t.length > 30).slice(0, 20);
    if (paras.length) sections.push({ type: 'paras', texts: paras });
  } else {
    for (const h of headings) {
      const text = h.innerText.trim();
      if (!text || text.length < 2) continue;
      const level = parseInt(h.tagName[1]);
      sections.push({ type: 'heading', level, text });
      let next = h.nextElementSibling, c = 0;
      while (next && !['H1','H2','H3','H4'].includes(next.tagName) && c < 6) {
        const t = next.innerText.trim();
        if (t.length > 20) sections.push({ type: 'paras', texts: [t] });
        next = next.nextElementSibling; c++;
      }
    }
  }

  // Images: prefer larger ones, from main content area
  const images = Array.from(main.querySelectorAll('img[src]'))
    .map(img => ({
      src: img.src,
      alt: img.alt || '',
      w: img.naturalWidth  || img.width  || 0,
      h: img.naturalHeight || img.height || 0,
    }))
    .filter(img =>
      img.src &&
      !img.src.startsWith('data:') &&
      /\.(png|jpg|jpeg|webp|gif|svg)(\?|$)/i.test(img.src) &&
      !img.src.includes('gravatar') &&
      !img.src.includes('favicon') &&
      (img.w > 80 || img.h > 80 || (!img.w && !img.h))
    )
    .sort((a, b) => (b.w * b.h) - (a.w * a.h))  // biggest first
    .slice(0, 15);

  // All links on the page (for discovering nav)
  const links = Array.from(document.querySelectorAll('a[href]'))
    .map(a => ({ href: a.href, text: a.innerText.trim().slice(0, 60) }))
    .filter(l => l.href && !l.href.startsWith('mailto:') && !l.href.startsWith('tel:') && l.href.startsWith('http'));

  return { title, metaDesc, sections, images, links };
};

function sectionsToMarkdown(data, pageUrl, imgMap) {
  const lines = [];
  lines.push(`# ${data.title || 'Untitled'}`);
  lines.push('');
  lines.push(`**URL:** ${pageUrl}`);
  if (data.metaDesc) { lines.push(`**Description:** ${data.metaDesc}`); }
  lines.push('');
  lines.push('---');
  lines.push('');

  for (const sec of data.sections) {
    if (sec.type === 'heading') {
      lines.push('#'.repeat(Math.min(sec.level + 1, 6)) + ' ' + sec.text);
      lines.push('');
    } else {
      for (const t of sec.texts) { lines.push(t); lines.push(''); }
    }
  }

  if (imgMap && imgMap.length > 0) {
    lines.push('---');
    lines.push('## Images');
    lines.push('');
    for (const { alt, relPath } of imgMap) {
      lines.push(`![${alt || 'image'}](${relPath})`);
    }
    lines.push('');
  }

  return lines.join('\n');
}

// ── Per-company crawler ───────────────────────────────────────────────────────
async function crawlCompany(page, company) {
  const website = company.links?.website || company.website || '';
  if (!website) return { pages: [], images: [], skipped: 'no website' };

  let siteOrigin;
  try { siteOrigin = new URL(website).origin; }
  catch (_) { return { pages: [], images: [], skipped: 'bad url' }; }

  const slug = company.slug;
  const compDir = path.join(OUT_DIR, slug);
  const imgDir  = path.join(compDir, 'images');
  fs.mkdirSync(imgDir, { recursive: true });

  const visited   = new Set();
  const toVisit   = [{ url: website, score: 99 }];
  const pageResults = [];
  let   totalImgs = 0;
  const allImgDls = [];

  while (toVisit.length > 0 && pageResults.length < MAX_PAGES) {
    toVisit.sort((a, b) => b.score - a.score);
    const { url } = toVisit.shift();
    const norm = normalizeUrl(url);
    if (!norm || visited.has(norm)) continue;
    visited.add(norm);

    // ── Load page (with redirect-recovery) ──
    let data;
    try {
      try {
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: PAGE_TIMEOUT_MS });
      } catch (gotoErr) {
        // "interrupted by another navigation" → follow the redirect
        if (gotoErr.message.includes('interrupted by another navigation')) {
          await page.waitForLoadState('domcontentloaded', { timeout: 15000 });
          // update siteOrigin to reflect the final URL after redirect
          try { siteOrigin = new URL(page.url()).origin; } catch(_) {}
        } else {
          throw gotoErr;
        }
      }
      await page.waitForTimeout(CONTENT_WAIT_MS);
      data = await page.evaluate(EXTRACT_FN);
    } catch (err) {
      pageResults.push({ url, status: 'failed', error: err.message.slice(0, 100) });
      continue;
    }

    // ── Download images in parallel ──
    const imgSrcs = data.images
      .filter(img => isSameDomain(img.src, siteOrigin) || img.src.includes('cdn') || img.src.includes('assets'))
      .map(img => img.src)
      .slice(0, Math.max(0, MAX_IMAGES - totalImgs));

    const downloaded = imgSrcs.length > 0
      ? await downloadImages(imgSrcs, imgDir, totalImgs)
      : [];

    const imgMap = downloaded.map(d => ({
      alt: (data.images.find(i => i.src === d.src)?.alt) || '',
      relPath: `images/${d.fname}`,
    }));
    totalImgs += downloaded.length;
    allImgDls.push(...downloaded.map(d => ({ url: d.src, file: d.fname })));

    // ── Write Markdown ──
    const relFile  = urlToRelFile(url);
    const absFile  = path.join(compDir, relFile);
    fs.mkdirSync(path.dirname(absFile), { recursive: true });
    fs.writeFileSync(absFile, sectionsToMarkdown(data, url, imgMap), 'utf8');

    pageResults.push({
      url,
      route: (() => { try { return new URL(url).pathname || '/'; } catch(_) { return '/'; } })(),
      file: relFile,
      status: 'success',
      images_saved: downloaded.length,
    });

    // ── Queue new links ──
    if (pageResults.length < MAX_PAGES) {
      for (const { href } of data.links) {
        if (!isSameDomain(href, siteOrigin)) continue;
        if (isSkippable(href)) continue;
        const n = normalizeUrl(href);
        if (!n || visited.has(n)) continue;
        toVisit.push({ url: href, score: navScore(href) });
      }
    }

    if (toVisit.length > 0 && pageResults.length < MAX_PAGES) {
      await page.waitForTimeout(NAV_PAUSE_MS);
    }
  }

  return { pages: pageResults, images: allImgDls };
}

// ── Setup company folder ──────────────────────────────────────────────────────
function setupFolder(slug) {
  const compDir = path.join(OUT_DIR, slug);
  fs.mkdirSync(compDir, { recursive: true });
  const src = path.join(YAML_DIR, `${slug}.yaml`);
  const dst = path.join(compDir, 'company.yaml');
  if (fs.existsSync(src) && !fs.existsSync(dst)) fs.copyFileSync(src, dst);
  return compDir;
}

// ── Worker: continuously pulls from shared queue ──────────────────────────────
async function worker(page, queue, doneSet, startTime) {
  while (queue.length > 0) {
    const company = queue.shift();
    if (!company) break;
    const slug = company.slug;

    let yamlDoc = company;
    try {
      const yp = path.join(YAML_DIR, `${slug}.yaml`);
      if (fs.existsSync(yp)) yamlDoc = yaml.load(fs.readFileSync(yp,'utf8'));
    } catch(_) {}

    setupFolder(slug);

    // Clear page state between companies to prevent JS from previous site
    // interfering with the next navigation
    try { await page.goto('about:blank', { timeout: 3000 }); } catch(_) {}

    let crawlResult;
    try {
      crawlResult = await crawlCompany(page, yamlDoc);
    } catch (err) {
      crawlResult = { pages: [], images: [], error: err.message.slice(0,200) };
    }

    // Write crawl summary
    const summary = {
      slug,
      name:    yamlDoc.name || company.name || slug,
      website: yamlDoc.links?.website || company.website || '',
      status:  yamlDoc.status || company.status || '',
      crawled_at: new Date().toISOString().split('T')[0],
      pages_visited:    (crawlResult.pages||[]).filter(p=>p.status==='success').length,
      pages_failed:     (crawlResult.pages||[]).filter(p=>p.status==='failed').length,
      images_downloaded: (crawlResult.images||[]).length,
      skipped: crawlResult.skipped || null,
      error:   crawlResult.error   || null,
      pages:  crawlResult.pages  || [],
      images: crawlResult.images || [],
    };
    try {
      fs.writeFileSync(
        path.join(OUT_DIR, slug, 'crawl_summary.yaml'),
        yaml.dump(summary, { lineWidth: 120, noRefs: true }),
        'utf8'
      );
    } catch(_) {}

    if (!crawlResult.error) {
      progress.done.push(slug);
    } else {
      progress.failed.push({ slug, error: crawlResult.error });
    }
    doneSet.add(slug);
    saveProgress();

    const elapsed = (Date.now() - startTime) / 1000;
    const total = progress.done.length + progress.failed.length;
    const rate = total / elapsed;
    const remaining = queue.length; // approximate
    const eta = rate > 0 ? Math.round(remaining / rate) : '?';
    log(`✓ ${slug} | ${summary.pages_visited}p ${summary.images_downloaded}img | done=${progress.done.length} fail=${progress.failed.length} | ${rate.toFixed(2)}/s ~${eta}s ETA`);
  }
}

// ── Main ──────────────────────────────────────────────────────────────────────
async function main() {
  log('=== YC Website Crawler v2 Starting ===');
  fs.mkdirSync(OUT_DIR, { recursive: true });

  loadProgress();
  const doneSet = new Set(progress.done);

  log('Reading CSV...');
  const allRows = readCSV(CSV_FILE);
  const active  = allRows.filter(r => ACTIVE_STATUSES.has(r.status) && r.slug);
  log(`Active companies: ${active.length}`);

  // Build work queue — skip already done or with existing crawl_summary
  const queue = active.filter(c => {
    if (doneSet.has(c.slug)) return false;
    const summaryPath = path.join(OUT_DIR, c.slug, 'crawl_summary.yaml');
    if (fs.existsSync(summaryPath)) { doneSet.add(c.slug); return false; }
    return true;
  });

  log(`Already done: ${active.length - queue.length}, Queued: ${queue.length}`);

  if (queue.length === 0) {
    log('All companies already processed!');
    printSummary(active.length);
    return;
  }

  log('Launching browser...');
  const browser = await chromium.launch({ headless: true });

  // Create page pool
  const pages = [];
  for (let i = 0; i < CONCURRENCY; i++) {
    const ctx = await browser.newContext({
      userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
      viewport:  { width: 1280, height: 900 },
      ignoreHTTPSErrors: true,
    });
    const p = await ctx.newPage();
    // Block heavy non-content resources for speed
    await p.route('**/*', route => {
      const rt = route.request().resourceType();
      if (['font', 'media'].includes(rt)) return route.abort();
      return route.continue();
    });
    pages.push(p);
  }

  const startTime = Date.now();

  // Launch N workers that all share the same queue array
  await Promise.all(pages.map(p => worker(p, queue, doneSet, startTime)));

  await browser.close();
  log('Browser closed.');

  saveProgress(true);
  printSummary(active.length);
}

function printSummary(total) {
  log('\n========== FINAL CRAWL REPORT ==========');
  log(`Total active companies: ${total}`);
  log(`Successfully crawled:   ${progress.done.length}`);
  log(`Failed:                 ${progress.failed.length}`);
  log(`Coverage: ${Math.round((progress.done.length + progress.failed.length) / total * 100)}%`);
  if (progress.failed.length > 0) {
    log('Sample failures (first 10):');
    for (const f of progress.failed.slice(0, 10)) log(`  ${f.slug}: ${(f.error||'').slice(0,80)}`);
    if (progress.failed.length > 10) log(`  ... and ${progress.failed.length - 10} more`);
  }
  log('========================================');
}

main().catch(err => {
  log(`FATAL: ${err.message}\n${err.stack}`);
  process.exit(1);
});
