// Fetch all YC companies via Algolia API (public search-only key embedded in the page).
// Strategy: paginate by batch filter to avoid Algolia's 1000-item offset cap.

const { chromium } = require('playwright');
const https = require('https');
const fs = require('fs');
const path = require('path');

const OUTPUT_FILE = path.join(__dirname, 'yc_companies.csv');
const ALGOLIA_BASE = 'https://45bwzj1sgc-dsn.algolia.net/1/indexes/*/queries';
const INDEX_NAME = 'YCCompany_production';

function escapeCSV(val) {
  if (val === null || val === undefined) return '';
  const str = String(val).trim();
  if (str.includes(',') || str.includes('"') || str.includes('\n') || str.includes('\r')) {
    return '"' + str.replace(/"/g, '""') + '"';
  }
  return str;
}

function algoliaPost(appId, apiKey, requests) {
  return new Promise((resolve, reject) => {
    const body = JSON.stringify({ requests });
    const options = {
      hostname: '45bwzj1sgc-dsn.algolia.net',
      path: '/1/indexes/*/queries',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(body),
        'x-algolia-application-id': appId,
        'x-algolia-api-key': apiKey,
      },
    };
    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try { resolve(JSON.parse(data)); }
        catch (e) { reject(new Error(`Parse error (${res.statusCode}): ${data.substring(0, 300)}`)); }
      });
    });
    req.on('error', reject);
    req.write(body);
    req.end();
  });
}

async function captureCredentials() {
  console.log('Launching browser to capture Algolia credentials...');
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    viewport: { width: 1280, height: 900 },
  });

  let appId = null;
  let apiKey = null;

  context.on('request', (request) => {
    const url = request.url();
    if (url.includes('algolia.net')) {
      const u = new URL(url);
      if (!appId) appId = u.searchParams.get('x-algolia-application-id');
      if (!apiKey) apiKey = u.searchParams.get('x-algolia-api-key');
    }
  });

  const page = await context.newPage();
  await page.goto('https://www.ycombinator.com/companies', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(2000);
  await browser.close();

  if (!appId || !apiKey) throw new Error('Failed to capture Algolia credentials from page');
  console.log(`App ID: ${appId}, API Key: ${apiKey.substring(0, 12)}...`);
  return { appId, apiKey };
}

async function fetchAllBatches(appId, apiKey) {
  // Facets-only query to get all batch names and counts
  const result = await algoliaPost(appId, apiKey, [{
    indexName: INDEX_NAME,
    params: 'query=&hitsPerPage=0&facets=%5B%22batch%22%5D&analytics=false&attributesToRetrieve=%5B%5D&attributesToHighlight=%5B%5D',
  }]);
  const batchFacets = result.results[0].facets.batch || {};
  return Object.entries(batchFacets).sort((a, b) => b[1] - a[1]);
}

function flattenHit(hit) {
  const arr = (v) => Array.isArray(v) ? v.join('; ') : (v || '');
  const launchYear = hit.launched_at ? new Date(hit.launched_at * 1000).getFullYear() : '';
  return {
    id: hit.id != null ? String(hit.id) : (hit.objectID || ''),
    name: hit.name || '',
    slug: hit.slug || '',
    former_names: arr(hit.former_names),
    batch: hit.batch || '',
    status: hit.status || '',
    stage: hit.stage || '',
    all_locations: hit.all_locations || '',
    regions: arr(hit.regions),
    country: hit.country || '',
    industry: hit.industry || '',
    subindustry: hit.subindustry || '',
    industries: arr(hit.industries),
    tags: arr(hit.tags),
    one_liner: hit.one_liner || '',
    long_description: (hit.long_description || '').replace(/[\r\n\t]+/g, ' ').trim(),
    website: hit.website || '',
    top_company: hit.top_company != null ? String(hit.top_company) : '',
    team_size: hit.team_size != null ? String(hit.team_size) : '',
    launch_year: launchYear ? String(launchYear) : '',
    is_hiring: hit.isHiring != null ? String(hit.isHiring) : '',
    nonprofit: hit.nonprofit != null ? String(hit.nonprofit) : '',
    objectID: hit.objectID || '',
  };
}

async function fetchBatch(appId, apiKey, batchName, expectedCount) {
  // Filter by batch; use hitsPerPage=1000 to get all at once (max batch size ~400)
  const filter = encodeURIComponent(`batch:"${batchName}"`);
  const companies = [];
  let page = 0;
  let fetched = 0;

  while (fetched < expectedCount) {
    const params = `query=&hitsPerPage=1000&page=${page}&filters=${filter}&analytics=false&attributesToHighlight=%5B%5D`;
    const result = await algoliaPost(appId, apiKey, [{ indexName: INDEX_NAME, params }]);
    const r = result.results[0];
    if (!r || !r.hits || r.hits.length === 0) break;
    for (const hit of r.hits) companies.push(flattenHit(hit));
    fetched += r.hits.length;
    if (fetched >= r.nbHits) break;
    page++;
  }
  return companies;
}

async function main() {
  const { appId, apiKey } = await captureCredentials();

  console.log('\nFetching all batch names...');
  const batches = await fetchAllBatches(appId, apiKey);
  const totalExpected = batches.reduce((sum, [, n]) => sum + n, 0);
  console.log(`Found ${batches.length} batches, ${totalExpected} total companies`);
  console.log('Top 5 batches:', batches.slice(0, 5).map(([b, n]) => `${b}(${n})`).join(', '));

  const seen = new Set();
  const allCompanies = [];

  const CONCURRENCY = 5;
  let batchIdx = 0;

  while (batchIdx < batches.length) {
    const chunk = batches.slice(batchIdx, batchIdx + CONCURRENCY);
    const results = await Promise.all(chunk.map(([batchName, count]) =>
      fetchBatch(appId, apiKey, batchName, count)
        .catch(err => { console.error(`Error fetching batch "${batchName}": ${err.message}`); return []; })
    ));

    for (const companies of results) {
      for (const c of companies) {
        const key = c.objectID || c.slug || c.name;
        if (key && !seen.has(key)) {
          seen.add(key);
          allCompanies.push(c);
        }
      }
    }

    batchIdx += CONCURRENCY;
    const progress = Math.round(allCompanies.length / totalExpected * 100);
    console.log(`Batches ${batchIdx}/${batches.length}: ${allCompanies.length}/${totalExpected} companies (${progress}%)`);

    await new Promise(r => setTimeout(r, 150));
  }

  // Also fetch companies without a batch (if any)
  console.log('\nFetching companies without batch (if any)...');
  try {
    const noBatchResult = await algoliaPost(appId, apiKey, [{
      indexName: INDEX_NAME,
      params: 'query=&hitsPerPage=1000&page=0&filters=NOT%20batch%3A*&analytics=false&attributesToHighlight=%5B%5D',
    }]);
    const extra = noBatchResult.results[0]?.hits || [];
    for (const hit of extra) {
      const key = hit.objectID || hit.slug || hit.name;
      if (key && !seen.has(key)) {
        seen.add(key);
        allCompanies.push(flattenHit(hit));
      }
    }
    if (extra.length) console.log(`  Found ${extra.length} companies without batch`);
  } catch (_) {}

  console.log(`\nFetch complete. Unique companies: ${allCompanies.length} of ${totalExpected} expected.`);

  if (allCompanies.length < totalExpected * 0.99) {
    console.warn(`WARNING: Got ${allCompanies.length} but expected ${totalExpected}. Check for gaps.`);
  } else {
    console.log('Validation OK: count matches expected total within 1%.');
  }

  // Write CSV
  const HEADERS = ['id', 'name', 'slug', 'former_names', 'batch', 'status', 'stage',
    'all_locations', 'regions', 'country', 'industry', 'subindustry', 'industries', 'tags',
    'one_liner', 'long_description', 'website', 'top_company', 'team_size',
    'launch_year', 'is_hiring', 'nonprofit', 'objectID'];
  const csvLines = [HEADERS.join(',')];
  for (const c of allCompanies) {
    csvLines.push(HEADERS.map(h => escapeCSV(c[h] || '')).join(','));
  }
  fs.writeFileSync(OUTPUT_FILE, csvLines.join('\n'), 'utf8');
  console.log(`\nCSV saved: ${OUTPUT_FILE}`);
  console.log(`Rows (excl. header): ${allCompanies.length}`);

  // Summary stats
  const batchCounts = {};
  for (const c of allCompanies) {
    if (c.batch) batchCounts[c.batch] = (batchCounts[c.batch] || 0) + 1;
  }
  const topBatches = Object.entries(batchCounts).sort((a, b) => b[1] - a[1]).slice(0, 8);
  console.log('\nTop batches:', topBatches.map(([b, n]) => `${b}(${n})`).join(', '));

  const withLocation = allCompanies.filter(c => c.all_locations).length;
  const withWebsite = allCompanies.filter(c => c.website).length;
  console.log(`Companies with location: ${withLocation}, with website: ${withWebsite}`);
}

main().catch(err => {
  console.error('Fatal:', err);
  process.exit(1);
});
