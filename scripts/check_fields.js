const { chromium } = require('playwright');
const https = require('https');

async function main() {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36' });
  let appId, apiKey;
  context.on('request', r => {
    const u = r.url();
    if (u.includes('algolia.net')) {
      const uo = new URL(u);
      if (!appId) appId = uo.searchParams.get('x-algolia-application-id');
      if (!apiKey) apiKey = uo.searchParams.get('x-algolia-api-key');
    }
  });
  const page = await context.newPage();
  await page.goto('https://www.ycombinator.com/companies', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(2000);
  await browser.close();

  // Fetch one company to see all available fields
  const body = JSON.stringify({ requests: [{ indexName: 'YCCompany_production', params: 'query=doordash&hitsPerPage=1&analytics=false' }] });
  const result = await new Promise((resolve, reject) => {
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
    const req = https.request(options, res => {
      let d = '';
      res.on('data', c => d += c);
      res.on('end', () => resolve(JSON.parse(d)));
    });
    req.on('error', reject);
    req.write(body);
    req.end();
  });

  const hit = result.results[0].hits[0];
  console.log('All fields in a hit:');
  console.log(JSON.stringify(hit, null, 2));
}

main().catch(console.error);
