const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUTPUT_FILE = path.join(__dirname, 'yc_companies.csv');
const URL = 'https://www.ycombinator.com/companies';

function escapeCSV(val) {
  if (val === null || val === undefined) return '';
  const str = String(val).trim();
  if (str.includes(',') || str.includes('"') || str.includes('\n') || str.includes('\r')) {
    return '"' + str.replace(/"/g, '""') + '"';
  }
  return str;
}

function rowToCSV(fields) {
  return fields.map(escapeCSV).join(',');
}

async function extractCompanies(page) {
  return await page.evaluate(() => {
    const results = [];
    // YC companies page renders _ycdc-with-filters or similar class; try multiple selectors
    const cards = document.querySelectorAll('a[class*="company"]');
    for (const card of cards) {
      try {
        const name = card.querySelector('span[class*="name"], h2, [class*="company-name"]')?.textContent?.trim() || '';
        const oneLiner = card.querySelector('[class*="tagline"], [class*="description"], [class*="pitch"]')?.textContent?.trim() || '';
        const batch = card.querySelector('[class*="batch"], [class*="pill"][class*="batch"]')?.textContent?.trim() || '';
        const location = card.querySelector('[class*="location"], [class*="region"]')?.textContent?.trim() || '';
        const industries = Array.from(card.querySelectorAll('[class*="industry"], [class*="tag"]'))
          .map(el => el.textContent.trim())
          .filter(t => t.length > 0)
          .join('; ');
        const href = card.getAttribute('href') || '';
        results.push({ name, oneLiner, batch, location, industries, href });
      } catch (_) {}
    }
    return results;
  });
}

// Broader extraction using data-company or known YC DOM patterns
async function extractAllCards(page) {
  return await page.evaluate(() => {
    const results = [];
    // Try the known structure: each company is an <a> tag wrapping the card
    const selector = 'a[href^="/companies/"]';
    const cards = document.querySelectorAll(selector);

    for (const card of cards) {
      try {
        const allText = card.innerText.split('\n').map(s => s.trim()).filter(s => s.length > 0);

        // Name is usually the first bold/heading element
        const nameEl = card.querySelector('span[class*="coName"], [class*="company_name"], strong, h2, h3, [data-testid*="name"]');
        const name = nameEl ? nameEl.textContent.trim() : (allText[0] || '');

        // One liner / description
        const descEl = card.querySelector('[class*="tagline"], [class*="descript"], [class*="pitch"], [class*="blurb"]');
        const oneLiner = descEl ? descEl.textContent.trim() : '';

        // Batch - look for pill-style tags like "W24", "S23"
        const batchEl = Array.from(card.querySelectorAll('*')).find(el => {
          const t = el.textContent.trim();
          return /^[WS]\d{2}$|^[WS]\d{4}$/.test(t) && el.children.length === 0;
        });
        const batch = batchEl ? batchEl.textContent.trim() : '';

        // Location
        const locEl = card.querySelector('[class*="location"], [class*="region"], [class*="hq"]');
        const location = locEl ? locEl.textContent.trim() : '';

        // Industry tags
        const tagEls = card.querySelectorAll('[class*="pill"]:not([class*="batch"]), [class*="tag"], [class*="industry"]');
        const industries = Array.from(tagEls)
          .map(el => el.textContent.trim())
          .filter(t => t.length > 0 && !/^[WS]\d{2}$|^[WS]\d{4}$/.test(t))
          .join('; ');

        const href = card.getAttribute('href') || '';
        const slug = href.replace('/companies/', '').split('?')[0];

        // Team size / founded
        const teamEl = card.querySelector('[class*="team"], [class*="size"], [class*="employ"]');
        const teamSize = teamEl ? teamEl.textContent.trim() : '';

        if (name) {
          results.push({ name, oneLiner, batch, location, industries, teamSize, slug, href });
        }
      } catch (e) {}
    }
    return results;
  });
}

async function main() {
  console.log('Launching browser...');
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    viewport: { width: 1280, height: 900 },
  });
  const page = await context.newPage();

  console.log('Navigating to YC companies page...');
  await page.goto(URL, { waitUntil: 'networkidle', timeout: 60000 });

  // Wait for initial content
  await page.waitForTimeout(3000);

  // Check what's on the page
  const pageTitle = await page.title();
  console.log('Page title:', pageTitle);

  // Try to detect the structure
  const companyLinks = await page.$$('a[href^="/companies/"]');
  console.log(`Initial company links found: ${companyLinks.length}`);

  if (companyLinks.length === 0) {
    // Try to find any structure
    const bodyHTML = await page.evaluate(() => document.body.innerHTML.substring(0, 2000));
    console.log('Body preview:', bodyHTML);
  }

  const seen = new Set();
  const companies = [];

  async function scrapeVisible() {
    const cards = await extractAllCards(page);
    let newCount = 0;
    for (const c of cards) {
      const key = c.slug || c.name;
      if (key && !seen.has(key)) {
        seen.add(key);
        companies.push(c);
        newCount++;
      }
    }
    return newCount;
  }

  // Initial scrape
  let newItems = await scrapeVisible();
  console.log(`After initial load: ${companies.length} companies (${newItems} new)`);

  // Scroll loop
  let scrollAttempts = 0;
  let noNewCount = 0;
  const MAX_NO_NEW = 5;
  const SCROLL_PAUSE = 1500;

  while (noNewCount < MAX_NO_NEW) {
    // Scroll to bottom
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(SCROLL_PAUSE);

    // Wait for network to settle
    try {
      await page.waitForLoadState('networkidle', { timeout: 5000 });
    } catch (_) {}

    newItems = await scrapeVisible();
    scrollAttempts++;

    if (newItems === 0) {
      noNewCount++;
      console.log(`Scroll ${scrollAttempts}: no new companies (${noNewCount}/${MAX_NO_NEW} consecutive). Total: ${companies.length}`);
    } else {
      noNewCount = 0;
      console.log(`Scroll ${scrollAttempts}: +${newItems} new. Total: ${companies.length}`);
    }

    // Extra pause every 20 scrolls
    if (scrollAttempts % 20 === 0) {
      console.log(`  [pausing 2s at scroll ${scrollAttempts}]`);
      await page.waitForTimeout(2000);
    }
  }

  console.log(`\nScrolling complete. Final count: ${companies.length} unique companies.`);
  console.log(`Total scroll attempts: ${scrollAttempts}`);

  // Validation: one more scroll to confirm no new items
  console.log('\nValidation: doing 3 extra scrolls to confirm completeness...');
  let validationNew = 0;
  for (let i = 0; i < 3; i++) {
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(2000);
    validationNew += await scrapeVisible();
  }
  console.log(`Validation scrolls found ${validationNew} additional companies.`);

  await browser.close();

  // Write CSV
  const headers = ['name', 'oneLiner', 'batch', 'location', 'industries', 'teamSize', 'slug', 'href'];
  const csvLines = [headers.join(',')];
  for (const c of companies) {
    csvLines.push(rowToCSV(headers.map(h => c[h] || '')));
  }
  fs.writeFileSync(OUTPUT_FILE, csvLines.join('\n'), 'utf8');

  console.log(`\nCSV saved to: ${OUTPUT_FILE}`);
  console.log(`Total rows (excluding header): ${companies.length}`);

  // Summary stats
  const batches = {};
  for (const c of companies) {
    if (c.batch) batches[c.batch] = (batches[c.batch] || 0) + 1;
  }
  const topBatches = Object.entries(batches).sort((a, b) => b[1] - a[1]).slice(0, 5);
  console.log('\nTop batches:', topBatches.map(([b, n]) => `${b}(${n})`).join(', '));
}

main().catch(err => {
  console.error('Fatal error:', err);
  process.exit(1);
});
