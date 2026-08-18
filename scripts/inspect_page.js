// Inspect page structure to understand the DOM and API calls
const { chromium } = require('playwright');

async function main() {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    viewport: { width: 1280, height: 900 },
  });

  // Intercept API responses
  const apiResponses = [];
  context.on('response', async (response) => {
    const url = response.url();
    const ct = response.headers()['content-type'] || '';
    if ((url.includes('api') || url.includes('algolia') || url.includes('companies')) && ct.includes('json')) {
      try {
        const body = await response.text();
        const preview = body.substring(0, 500);
        apiResponses.push({ url, preview, status: response.status() });
      } catch (_) {}
    }
  });

  const page = await context.newPage();
  console.log('Navigating...');
  await page.goto('https://www.ycombinator.com/companies', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(3000);

  // Capture DOM structure of first card
  const domInfo = await page.evaluate(() => {
    const links = document.querySelectorAll('a[href^="/companies/"]');
    if (!links.length) return { count: 0, html: document.body.innerHTML.substring(0, 3000) };

    const first = links[0];
    return {
      count: links.length,
      firstCardHTML: first.outerHTML.substring(0, 2000),
      firstCardClasses: first.className,
      parentClasses: first.parentElement?.className,
      grandparentClasses: first.parentElement?.parentElement?.className,
      innerText: first.innerText,
    };
  });

  console.log('\n=== DOM INFO ===');
  console.log('Company links found:', domInfo.count);
  console.log('First card classes:', domInfo.firstCardClasses);
  console.log('Parent classes:', domInfo.parentClasses);
  console.log('\nFirst card HTML:');
  console.log(domInfo.firstCardHTML || domInfo.html);
  console.log('\nFirst card text:');
  console.log(domInfo.innerText);

  console.log('\n=== API RESPONSES ===');
  for (const r of apiResponses) {
    console.log(`\nURL: ${r.url}`);
    console.log(`Status: ${r.status}`);
    console.log(`Preview: ${r.preview}`);
  }

  // Scroll once and capture next API call
  console.log('\n=== SCROLLING ONCE ===');
  const beforeScroll = apiResponses.length;
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(3000);
  console.log(`API calls after scroll: ${apiResponses.length - beforeScroll} new`);
  for (const r of apiResponses.slice(beforeScroll)) {
    console.log(`\nURL: ${r.url}`);
    console.log(`Preview: ${r.preview}`);
  }

  await browser.close();
}

main().catch(console.error);
