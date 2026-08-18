'use strict';
// Run: node generate_analyzed_report.js
// Regenerates ai_companies_analyzed.txt with all AI companies that now have analysis.md

const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const YC_DIR = path.join(__dirname, 'yc_companies');
const SLUGS_FILE = path.join(__dirname, 'ai_slugs.json');

if (!fs.existsSync(SLUGS_FILE)) {
  console.error('ai_slugs.json not found. Run the data build script first.');
  process.exit(1);
}

const needingAnalysis = JSON.parse(fs.readFileSync(SLUGS_FILE, 'utf8'));
const analyzed = [];
const missing = [];

for (const slug of needingAnalysis) {
  const analysisPath = path.join(YC_DIR, slug, 'analysis.md');
  if (!fs.existsSync(analysisPath)) {
    missing.push(slug);
    continue;
  }
  const yamlPath = path.join(YC_DIR, slug, 'company.yaml');
  let data = {};
  try { data = yaml.load(fs.readFileSync(yamlPath, 'utf8')) || {}; } catch {}
  analyzed.push({
    slug,
    name: data.name || slug,
    batch: data.batch || '',
    status: data.status || '',
    country: data.country || '',
    industries: (data.industries || []).join(', ')
  });
}

analyzed.sort((a, b) => a.slug.localeCompare(b.slug));

const lines = [
  `# AI Companies Analyzed — Report generated ${new Date().toISOString().slice(0, 10)}`,
  '# AI companies from yc_companies/ that previously lacked analysis.md',
  '# and have now received a comprehensive VC analyst investment memo.',
  '',
  `# Total analyzed: ${analyzed.length} / ${needingAnalysis.length}`,
  `# Still remaining: ${missing.length}`,
  '',
  'slug | company_name | batch | status | country | industries',
  '-'.repeat(90),
  ...analyzed.map(c => `${c.slug} | ${c.name} | ${c.batch} | ${c.status} | ${c.country} | ${c.industries}`)
];

fs.writeFileSync(path.join(__dirname, 'ai_companies_analyzed.txt'), lines.join('\n'));
console.log(`Done: ${analyzed.length} analyzed, ${missing.length} remaining`);
console.log('Written to ai_companies_analyzed.txt');
