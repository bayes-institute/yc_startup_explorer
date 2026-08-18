const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const outputDir = path.join(root, 'outputs', 'global_industry_classification');
const assignmentsPath = path.join(outputDir, 'industry_assignments.json');
const taxonomyPath = path.join(outputDir, 'industry_taxonomy.json');

const assignments = JSON.parse(fs.readFileSync(assignmentsPath, 'utf8'));
const taxonomy = JSON.parse(fs.readFileSync(taxonomyPath, 'utf8'));
const validTags = new Set(taxonomy.map((row) => row.tag));
const yamlFiles = fs.readdirSync(yamlRoot).filter((name) => name.endsWith('.yaml')).sort();

function quoted(value) {
  return JSON.stringify(value);
}

function makeBlock(row, newline) {
  return [
    'market_industries:',
    `  primary: ${quoted(row.primary_industry)}`,
    `  secondary: ${row.secondary_industry ? quoted(row.secondary_industry) : 'null'}`,
    '',
  ].join(newline);
}

function removeBlock(text) {
  return text.replace(/^market_industries:\r?\n  primary:.*\r?\n  secondary:.*\r?\n(?:\r?\n)?/m, '');
}

if (assignments.length !== yamlFiles.length || assignments.length !== 6135) {
  throw new Error(`Expected 6,135 assignments and YAMLs; got ${assignments.length} assignments and ${yamlFiles.length} YAMLs.`);
}

const byFile = new Map();
for (const row of assignments) {
  if (byFile.has(row.file)) throw new Error(`Duplicate assignment: ${row.file}`);
  if (!validTags.has(row.primary_industry)) throw new Error(`Invalid primary tag in ${row.file}: ${row.primary_industry}`);
  if (row.secondary_industry && !validTags.has(row.secondary_industry)) throw new Error(`Invalid secondary tag in ${row.file}: ${row.secondary_industry}`);
  if (row.secondary_industry === row.primary_industry) throw new Error(`Duplicate primary and secondary in ${row.file}`);
  byFile.set(row.file, row);
}

const prepared = [];
for (const file of yamlFiles) {
  const row = byFile.get(file);
  if (!row) throw new Error(`No assignment for ${file}`);
  const filePath = path.join(yamlRoot, file);
  const original = fs.readFileSync(filePath, 'utf8');
  const newline = original.includes('\r\n') ? '\r\n' : '\n';
  const withoutExisting = removeBlock(original);
  const tagMatches = withoutExisting.match(/^tags:/gm) || [];
  if (tagMatches.length !== 1) throw new Error(`Expected one top-level tags key in ${file}; found ${tagMatches.length}.`);
  const proposed = withoutExisting.replace(/^tags:/m, `${makeBlock(row, newline)}tags:`);

  // Validate every proposed document before any file is changed.
  const parsedBefore = yaml.load(withoutExisting) || {};
  const parsedAfter = yaml.load(proposed) || {};
  if (JSON.stringify(parsedAfter.industries ?? null) !== JSON.stringify(parsedBefore.industries ?? null)) {
    throw new Error(`Existing industries changed in proposed document for ${file}`);
  }
  if (parsedAfter.market_industries?.primary !== row.primary_industry ||
      (parsedAfter.market_industries?.secondary ?? null) !== (row.secondary_industry ?? null)) {
    throw new Error(`Proposed market_industries failed validation for ${file}`);
  }
  if (removeBlock(proposed) !== withoutExisting) throw new Error(`Non-target content changed in proposed document for ${file}`);
  prepared.push({ filePath, proposed, originalWithoutBlock: withoutExisting, row });
}

for (const item of prepared) fs.writeFileSync(item.filePath, item.proposed, 'utf8');

// Re-read all files and verify both the schema and byte-for-byte preservation of
// every pre-existing character after removing the newly managed block.
let withSecondary = 0;
const primaryCounts = new Map();
const secondaryCounts = new Map();
for (const item of prepared) {
  const written = fs.readFileSync(item.filePath, 'utf8');
  const parsed = yaml.load(written) || {};
  if (removeBlock(written) !== item.originalWithoutBlock) throw new Error(`Post-write preservation check failed: ${item.row.file}`);
  if (parsed.market_industries?.primary !== item.row.primary_industry ||
      (parsed.market_industries?.secondary ?? null) !== (item.row.secondary_industry ?? null)) {
    throw new Error(`Post-write schema check failed: ${item.row.file}`);
  }
  primaryCounts.set(item.row.primary_industry, (primaryCounts.get(item.row.primary_industry) || 0) + 1);
  if (item.row.secondary_industry) {
    withSecondary++;
    secondaryCounts.set(item.row.secondary_industry, (secondaryCounts.get(item.row.secondary_industry) || 0) + 1);
  }
}

const sortCounts = (map) => [...map.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
const reportLines = [
  '# Global YC Company Industry Taxonomy',
  '',
  `Classified and verified: **${assignments.length.toLocaleString('en-US')} companies**.`,
  '',
  'Each company now has a `market_industries` mapping with one compulsory `primary` tag and a nullable `secondary` tag. The original YC `industries` field is preserved unchanged.',
  '',
  '## Classification rules',
  '',
  '- AI is primary for every company in the supplied 1,310-company AI set, plus companies with explicit AI/ML metadata or unmistakably AI-native headline language.',
  '- For an AI company serving a substantive vertical, that vertical is secondary; general AI infrastructure has no secondary tag.',
  '- For non-AI companies, the operating industry is primary. Classic horizontal software is `Software`; vertical software uses its domain as primary and may use `Software` as secondary.',
  '- Secondary tags are only assigned where there is strong evidence of a genuine second high-level industry.',
  '',
  '## Taxonomy',
  '',
  ...taxonomy.flatMap((row) => [`- **${row.tag}:** ${row.definition}`, '']),
  '## Primary-tag distribution',
  '',
  '| Industry | Companies |',
  '|---|---:|',
  ...sortCounts(primaryCounts).map(([tag, count]) => `| ${tag} | ${count.toLocaleString('en-US')} |`),
  '',
  `Companies with a secondary tag: **${withSecondary.toLocaleString('en-US')}**.`,
  '',
  '## Secondary-tag distribution',
  '',
  '| Industry | Companies |',
  '|---|---:|',
  ...sortCounts(secondaryCounts).map(([tag, count]) => `| ${tag} | ${count.toLocaleString('en-US')} |`),
  '',
];
fs.writeFileSync(path.join(outputDir, 'README.md'), reportLines.join('\n'), 'utf8');

console.log(`Wrote and verified market_industries in ${prepared.length} YAML files.`);
console.log(`Primary tags: ${primaryCounts.size}; secondary tags present: ${withSecondary}.`);
console.log(`Report: ${path.join(outputDir, 'README.md')}`);
