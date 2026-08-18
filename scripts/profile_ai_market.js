const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const listPath = path.join(root, 'data', 'ai_companies_analyzed.txt');
const companiesRoot = path.join(root, 'yc_companies');

function parseList(text) {
  return text
    .split(/\r?\n/)
    .filter((line) => line.includes('|') && !/^\s*(#|-)/.test(line))
    .slice(1)
    .map((line) => {
      const [slug, companyName, batch, status, country, industries] = line.split('|').map((v) => v.trim());
      return { slug, companyName, batch, status, country, industries: industries ? industries.split(',').map((v) => v.trim()) : [] };
    });
}

function headerField(markdown, label) {
  const safe = label.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const match = markdown.match(new RegExp(`\\*\\*${safe}:\\*\\*\\s*([^\\n]+)`, 'i'));
  return match ? match[1].trim() : '';
}

function section(markdown, heading) {
  const safe = heading.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const match = markdown.match(new RegExp(`##\\s+(?:\\d+\\.\\s*)?${safe}\\s*\\r?\\n([\\s\\S]*?)(?=\\r?\\n##\\s+|$)`, 'i'));
  return match ? match[1].trim() : '';
}

function compact(text, limit = 1000) {
  return String(text || '')
    .replace(/\[[^\]]+\]\([^\)]+\)/g, (m) => m.replace(/\]\([^\)]+\)/, ']'))
    .replace(/[*_#>|`]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, limit);
}

function countValues(rows, accessor) {
  const counts = new Map();
  for (const row of rows) {
    for (const value of accessor(row)) {
      if (!value) continue;
      counts.set(value, (counts.get(value) || 0) + 1);
    }
  }
  return [...counts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
}

const listed = parseList(fs.readFileSync(listPath, 'utf8'));
const rows = listed.map((listedRow) => {
  const folder = path.join(companiesRoot, listedRow.slug);
  const meta = yaml.load(fs.readFileSync(path.join(folder, 'company.yaml'), 'utf8')) || {};
  const memo = fs.readFileSync(path.join(folder, 'analysis.md'), 'utf8');
  const category = (headerField(memo, 'Category') || headerField(memo, 'Sector')).split('|')[0].trim();
  return {
    ...listedRow,
    name: meta.name || listedRow.companyName,
    tagline: compact(meta.tagline, 300),
    description: compact(meta.description, 1200),
    industries: Array.isArray(meta.industries) && meta.industries.length ? meta.industries : listedRow.industries,
    category,
    dataConfidence: headerField(memo, 'Data Confidence').split('—')[0].trim(),
    executiveSummary: compact(section(memo, 'Executive Summary'), 1400),
    customerProfile: compact(section(memo, 'Customer Profile'), 1400),
    productMechanics: compact(section(memo, 'Product Mechanics') || section(memo, 'Solution and Product') || section(memo, 'Product'), 1400),
    keyWedge: compact(section(memo, 'Key Wedge and Differentiation'), 900),
  };
});

const outputDir = path.join(root, 'outputs', 'ai_market_cartography');
fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(path.join(outputDir, 'corpus_profiles.json'), JSON.stringify(rows, null, 2));

const industryCounts = countValues(rows, (r) => r.industries);
const categoryCounts = countValues(rows, (r) => r.category.split('/').map((v) => v.trim()));
const countryCounts = countValues(rows, (r) => [r.country || 'Unknown']);
const confidenceCounts = countValues(rows, (r) => [r.dataConfidence || 'Unknown']);

const report = [
  `Companies: ${rows.length}`,
  `With tagline: ${rows.filter((r) => r.tagline).length}`,
  `With description: ${rows.filter((r) => r.description).length}`,
  `With memo category: ${rows.filter((r) => r.category).length}`,
  `With customer profile: ${rows.filter((r) => r.customerProfile).length}`,
  '',
  'Top industries:',
  ...industryCounts.slice(0, 100).map(([k, v]) => `${v}\t${k}`),
  '',
  'Top memo category tokens:',
  ...categoryCounts.slice(0, 120).map(([k, v]) => `${v}\t${k}`),
  '',
  'Countries:',
  ...countryCounts.map(([k, v]) => `${v}\t${k}`),
  '',
  'Memo data confidence:',
  ...confidenceCounts.map(([k, v]) => `${v}\t${k}`),
].join('\n');
fs.writeFileSync(path.join(outputDir, 'corpus_profile.txt'), report);
console.log(report);
