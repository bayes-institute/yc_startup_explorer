const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const aiListPath = path.join(root, 'data', 'ai_companies_analyzed.txt');

function parseAiSlugs(text) {
  return new Set(text.split(/\r?\n/)
    .filter((line) => line.includes('|') && !/^\s*(#|-)/.test(line))
    .slice(1)
    .map((line) => line.split('|')[0].trim())
    .filter(Boolean));
}

const aiSlugs = parseAiSlugs(fs.readFileSync(aiListPath, 'utf8'));
const files = fs.readdirSync(yamlRoot).filter((name) => name.endsWith('.yaml')).sort();
const statusCounts = new Map();
const industryCounts = new Map();
const rows = [];
const parseErrors = [];

for (const file of files) {
  try {
    const data = yaml.load(fs.readFileSync(path.join(yamlRoot, file), 'utf8')) || {};
    const slug = data.slug || file.replace(/\.yaml$/, '');
    const industries = Array.isArray(data.industries) ? data.industries.filter(Boolean).map(String) : [];
    rows.push({
      file,
      slug,
      name: data.name || '',
      status: data.status || 'Unknown',
      tagline: data.tagline || '',
      description: data.description || '',
      industries,
      knownAi: aiSlugs.has(slug),
    });
    statusCounts.set(data.status || 'Unknown', (statusCounts.get(data.status || 'Unknown') || 0) + 1);
    for (const industry of industries) industryCounts.set(industry, (industryCounts.get(industry) || 0) + 1);
  } catch (error) {
    parseErrors.push({ file, error: error.message });
  }
}

const missingAiYaml = [...aiSlugs].filter((slug) => !rows.some((r) => r.slug === slug));
const active = rows.filter((r) => r.status === 'Active');
const activeFolders = new Set(fs.readdirSync(path.join(root, 'yc_companies'), { withFileTypes: true }).filter((e) => e.isDirectory()).map((e) => e.name));
const activeWithoutFolder = active.filter((r) => !activeFolders.has(r.slug)).map((r) => r.slug);

const sortedIndustries = [...industryCounts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
const sortedStatuses = [...statusCounts.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
const report = [
  `YAML files: ${files.length}`,
  `Parsed: ${rows.length}`,
  `Parse errors: ${parseErrors.length}`,
  `Known AI slugs: ${aiSlugs.size}`,
  `Known AI slugs matched to YAML: ${rows.filter((r) => r.knownAi).length}`,
  `Missing AI YAMLs: ${missingAiYaml.length}`,
  `With tagline: ${rows.filter((r) => r.tagline).length}`,
  `With description: ${rows.filter((r) => r.description).length}`,
  `With existing industries: ${rows.filter((r) => r.industries.length).length}`,
  `Active without yc_companies folder: ${activeWithoutFolder.length}`,
  '',
  'Statuses:',
  ...sortedStatuses.map(([key, count]) => `${count}\t${key}`),
  '',
  `Unique YC industry labels: ${sortedIndustries.length}`,
  'YC industry label frequencies:',
  ...sortedIndustries.map(([key, count]) => `${count}\t${key}`),
  '',
  'Active without folder:',
  ...activeWithoutFolder,
  '',
  'Missing AI YAMLs:',
  ...missingAiYaml,
  '',
  'Parse errors:',
  ...parseErrors.map((x) => `${x.file}\t${x.error}`),
].join('\n');

const outputDir = path.join(root, 'outputs', 'global_industry_classification');
fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(path.join(outputDir, 'profile.txt'), `${report}\n`);
fs.writeFileSync(path.join(outputDir, 'profiles.json'), JSON.stringify(rows, null, 2));
console.log(report);
