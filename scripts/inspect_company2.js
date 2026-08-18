const { chromium } = require('playwright');

async function main() {
  const slug = process.argv[2] || 'doordash';
  const url = `https://www.ycombinator.com/companies/${slug}`;
  console.log(`Inspecting: ${url}\n`);

  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();

  // Intercept API calls
  const apiCalls = [];
  page.on('response', async (resp) => {
    const u = resp.url();
    const ct = resp.headers()['content-type'] || '';
    if (ct.includes('json') && (u.includes('api') || u.includes('company') || u.includes('algolia'))) {
      try {
        const body = await resp.text();
        apiCalls.push({ url: u, preview: body.substring(0, 400) });
      } catch (_) {}
    }
  });

  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(2000);

  // Extract all visible text content in structured form
  const data = await page.evaluate(() => {
    function txt(el) { return el ? el.textContent.trim() : null; }
    function attr(el, a) { return el ? el.getAttribute(a) : null; }

    // Get all section content by looking for labeled sections
    const sections = {};
    const allDivs = document.querySelectorAll('div[class], section[class]');

    // Grab full page text by sections
    const body = document.body;

    // Try to find specific sections
    const result = {
      // Links in the page
      links: Array.from(document.querySelectorAll('a[href]')).map(a => ({
        text: a.textContent.trim().substring(0, 100),
        href: a.getAttribute('href'),
      })).filter(l => l.href && !l.href.startsWith('#') && l.text.length > 0),

      // Images with alt text (logos, avatars)
      images: Array.from(document.querySelectorAll('img[src]')).map(img => ({
        alt: img.getAttribute('alt'),
        src: img.getAttribute('src'),
      })),

      // All paragraphs
      paragraphs: Array.from(document.querySelectorAll('p')).map(p => p.textContent.trim()).filter(t => t.length > 5),

      // Full text content
      fullText: document.body.innerText,
    };

    return result;
  });

  console.log('=== LINKS ===');
  const externalLinks = data.links.filter(l => l.href.startsWith('http'));
  for (const l of externalLinks.slice(0, 30)) {
    console.log(`  ${l.text.substring(0,50)} → ${l.href.substring(0,100)}`);
  }

  console.log('\n=== PARAGRAPHS ===');
  for (const p of data.paragraphs.slice(0, 20)) {
    console.log(`  ${p.substring(0, 150)}`);
  }

  console.log('\n=== FULL PAGE TEXT (first 3000 chars) ===');
  console.log(data.fullText.substring(0, 3000));

  console.log('\n=== API CALLS ===');
  for (const c of apiCalls) {
    console.log(`URL: ${c.url}`);
    console.log(`Body: ${c.preview}`);
    console.log();
  }

  // Also dump the full inner text to a file
  const fs = require('fs');
  fs.writeFileSync(`${slug}_page_text.txt`, data.fullText);
  console.log(`\nFull text saved to ${slug}_page_text.txt`);

  await browser.close();
}

main().catch(console.error);
