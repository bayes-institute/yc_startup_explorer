/**
 * YC Company Profile Scraper
 *
 * Strategy: Each YC company page server-side renders all data into a `data-page`
 * JSON attribute on the React mount element. We use Playwright (1 browser, N concurrent pages)
 * to load each page, extract that attribute, parse it, and write a YAML file per company.
 */

const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');
const readline = require('readline');

const CSV_FILE   = path.join(__dirname, 'yc_companies.csv');
const OUT_DIR    = path.join(__dirname, 'yc_company_yamls');
const PROGRESS   = path.join(__dirname, 'scrape_progress.json');
const LOG_FILE   = path.join(__dirname, 'scrape_log.txt');

const CONCURRENCY    = 8;    // concurrent browser pages
const RETRY_MAX      = 3;
const RETRY_DELAY_MS = 2000;
const PAGE_TIMEOUT   = 25000; // 25s per page
const BATCH_PAUSE_MS = 150;   // polite pause between batches

// ── Helpers ──────────────────────────────────────────────────────────────────

function log(msg) {
  const line = `[${new Date().toISOString()}] ${msg}`;
  console.log(line);
  fs.appendFileSync(LOG_FILE, line + '\n');
}

function readCSV(file) {
  const content = fs.readFileSync(file, 'utf8');
  const lines = content.split('\n');
  const headers = lines[0].split(',').map(h => h.trim().replace(/^"|"$/g, ''));
  const rows = [];
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i].trim()) continue;
    // Simple CSV parse (handles quoted fields)
    const cols = [];
    let cur = '', inQ = false;
    for (const ch of lines[i]) {
      if (ch === '"') { inQ = !inQ; }
      else if (ch === ',' && !inQ) { cols.push(cur); cur = ''; }
      else cur += ch;
    }
    cols.push(cur);
    const row = {};
    headers.forEach((h, idx) => row[h] = cols[idx] || '');
    rows.push(row);
  }
  return rows;
}

function nullIfEmpty(v) {
  if (v === undefined || v === null || v === '') return null;
  if (Array.isArray(v) && v.length === 0) return null;
  return v;
}

function buildYamlDoc(raw, slug) {
  const c = raw.props?.company || {};
  const newsItems  = raw.props?.newsItems  || [];
  const founders   = raw.props?.founders || (c.founders || []);   // sometimes nested under company
  const jobPostings = raw.props?.jobPostings || [];
  const launches   = raw.props?.launches   || [];

  // Strip signed AWS URLs for images (they expire; keep static ones)
  const cleanUrl = (u) => {
    if (!u) return null;
    if (u.includes('X-Amz-Signature')) return u.split('?')[0]; // strip signing params
    return u || null;
  };

  const doc = {
    slug:        c.slug || slug,
    name:        nullIfEmpty(c.name),
    url:         `https://www.ycombinator.com/companies/${c.slug || slug}`,
    tagline:     nullIfEmpty(c.one_liner),
    description: nullIfEmpty(c.long_description),

    batch:       nullIfEmpty(c.batch),
    batch_name:  nullIfEmpty(c.batch_name),
    status:      nullIfEmpty(c.ycdc_status),
    year_founded: c.year_founded || null,
    team_size:   c.team_size || null,

    location: nullIfEmpty(c.location),
    city:     nullIfEmpty(c.city),
    country:  nullIfEmpty(c.country),

    industries: nullIfEmpty(c.tags),   // `tags` on this endpoint = industry tags
    tags:       nullIfEmpty(c.company_tags || null),

    links: {
      website:    nullIfEmpty(c.website),
      linkedin:   nullIfEmpty(c.linkedin_url),
      twitter:    nullIfEmpty(c.twitter_url),
      facebook:   nullIfEmpty(c.fb_url),
      crunchbase: nullIfEmpty(c.cb_url),
      github:     nullIfEmpty(c.github_url),
    },

    founders: founders.map(f => ({
      name:     nullIfEmpty(f.full_name),
      role:     nullIfEmpty(f.title),
      bio:      nullIfEmpty(f.founder_bio),
      twitter:  nullIfEmpty(f.twitter_url),
      linkedin: nullIfEmpty(f.linkedin_url),
      avatar:   cleanUrl(f.avatar_thumb_url),
    })),

    news: newsItems.map(n => ({
      title: nullIfEmpty(n.title),
      url:   nullIfEmpty(n.url),
      date:  nullIfEmpty(n.date),
    })),

    launches: launches.map(l => ({
      title: nullIfEmpty(l.title || l.name),
      url:   nullIfEmpty(l.url || l.hn_url),
      date:  nullIfEmpty(l.date),
    })),

    job_postings_count: jobPostings.length,

    meta: {
      company_id:        c.id || null,
      small_logo_url:    cleanUrl(c.small_logo_url),
      primary_group_partner: nullIfEmpty(c.primary_group_partner),
      scraped_at: new Date().toISOString().split('T')[0],
    },
  };

  return doc;
}

// ── Page extraction ───────────────────────────────────────────────────────────

async function scrapePage(page, slug) {
  const url = `https://www.ycombinator.com/companies/${slug}`;
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: PAGE_TIMEOUT });

  // Extract data-page attribute (SSR JSON, decoded automatically by browser)
  const dataPage = await page.evaluate(() => {
    const el = document.querySelector('[data-page]');
    return el ? el.getAttribute('data-page') : null;
  });

  if (!dataPage) throw new Error(`No data-page attribute found for ${slug}`);

  const raw = JSON.parse(dataPage);
  return buildYamlDoc(raw, slug);
}

async function scrapeWithRetry(page, slug) {
  let lastErr;
  for (let attempt = 1; attempt <= RETRY_MAX; attempt++) {
    try {
      return await scrapePage(page, slug);
    } catch (err) {
      lastErr = err;
      if (attempt < RETRY_MAX) {
        log(`  Retry ${attempt}/${RETRY_MAX} for ${slug}: ${err.message}`);
        await new Promise(r => setTimeout(r, RETRY_DELAY_MS * attempt));
      }
    }
  }
  throw lastErr;
}

// ── Progress tracking ─────────────────────────────────────────────────────────

function loadProgress() {
  try {
    return JSON.parse(fs.readFileSync(PROGRESS, 'utf8'));
  } catch (_) {
    return { done: [], failed: [] };
  }
}

function saveProgress(prog) {
  fs.writeFileSync(PROGRESS, JSON.stringify(prog, null, 2));
}

// ── Main ──────────────────────────────────────────────────────────────────────

async function main() {
  fs.mkdirSync(OUT_DIR, { recursive: true });

  log('Reading CSV...');
  const companies = readCSV(CSV_FILE);
  log(`Total companies in CSV: ${companies.length}`);

  const progress = loadProgress();
  const doneSet  = new Set(progress.done);
  const failSet  = new Set(progress.failed.map(f => f.slug));

  // Determine work queue: skip already done, retry failed
  const todo = companies
    .map(c => c.slug || c.name.toLowerCase().replace(/[^a-z0-9]+/g, '-'))
    .filter(slug => slug && !doneSet.has(slug));

  log(`Already done: ${doneSet.size}, To process: ${todo.length}`);

  if (todo.length === 0) {
    log('All companies already processed!');
    printSummary(progress, companies.length);
    return;
  }

  log('Launching browser...');
  const browser = await chromium.launch({ headless: true });

  // Create a pool of pages
  const pages = [];
  for (let i = 0; i < CONCURRENCY; i++) {
    const ctx = await browser.newContext({
      userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
      viewport: { width: 1280, height: 900 },
    });
    pages.push(await ctx.newPage());
  }

  let processed = 0;
  const startTime = Date.now();

  // Process in batches of CONCURRENCY
  for (let batchStart = 0; batchStart < todo.length; batchStart += CONCURRENCY) {
    const batch = todo.slice(batchStart, batchStart + CONCURRENCY);

    const results = await Promise.allSettled(
      batch.map((slug, i) => scrapeWithRetry(pages[i], slug))
    );

    for (let i = 0; i < batch.length; i++) {
      const slug = batch[i];
      const result = results[i];

      if (result.status === 'fulfilled') {
        const doc = result.value;
        const outPath = path.join(OUT_DIR, `${slug}.yaml`);
        fs.writeFileSync(outPath, yaml.dump(doc, {
          lineWidth: 120,
          noRefs: true,
          quotingType: '"',
          forceQuotes: false,
        }), 'utf8');
        doneSet.add(slug);
        progress.done.push(slug);
        progress.failed = progress.failed.filter(f => f.slug !== slug);
      } else {
        const errMsg = result.reason?.message || String(result.reason);
        log(`  FAILED ${slug}: ${errMsg}`);
        if (!failSet.has(slug)) {
          progress.failed.push({ slug, error: errMsg });
          failSet.add(slug);
        } else {
          const idx = progress.failed.findIndex(f => f.slug === slug);
          if (idx >= 0) progress.failed[idx].error = errMsg;
        }
      }
      processed++;
    }

    saveProgress(progress);

    const elapsed = (Date.now() - startTime) / 1000;
    const rate = processed / elapsed;
    const remaining = todo.length - processed;
    const eta = rate > 0 ? Math.round(remaining / rate) : '?';

    log(`Progress: ${doneSet.size}/${companies.length} done | ${progress.failed.length} failed | ~${eta}s remaining | ${rate.toFixed(1)}/s`);

    if (batchStart + CONCURRENCY < todo.length) {
      await new Promise(r => setTimeout(r, BATCH_PAUSE_MS));
    }
  }

  await browser.close();

  printSummary(progress, companies.length);
  saveProgress(progress);
}

function printSummary(progress, total) {
  const filesWritten = progress.done.length;
  const failed = progress.failed.length;
  log('\n========== VALIDATION REPORT ==========');
  log(`CSV input:     ${total} companies`);
  log(`YAML written:  ${filesWritten} files`);
  log(`Failed:        ${failed}`);
  log(`Match:         ${filesWritten === total ? 'YES ✓' : 'NO — gap of ' + (total - filesWritten)}`);
  if (failed > 0) {
    log('Failed slugs:');
    for (const f of progress.failed.slice(0, 20)) {
      log(`  ${f.slug}: ${f.error}`);
    }
    if (progress.failed.length > 20) log(`  ... and ${progress.failed.length - 20} more`);
  }
  log('========================================\n');
}

main().catch(err => {
  log(`FATAL: ${err.message}\n${err.stack}`);
  process.exit(1);
});
