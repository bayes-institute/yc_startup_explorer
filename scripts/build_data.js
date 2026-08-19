'use strict';

const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const YAML_DIR = path.join(__dirname, '..', 'yc_company_yamls');
const YC_DIR = path.join(__dirname, '..', 'yc_companies');
const PUBLIC_DIR = path.join(__dirname, '..', 'explorer', 'public');
const ANALYSIS_DIR = path.join(PUBLIC_DIR, 'analysis');

fs.mkdirSync(ANALYSIS_DIR, { recursive: true });

const yamlFiles = fs.readdirSync(YAML_DIR)
  .filter(name => name.endsWith('.yaml'))
  .sort();

const companies = [];
let analysisCount = 0;

for (const fileName of yamlFiles) {
  const slug = fileName.replace(/\.yaml$/, '');
  const yamlPath = path.join(YAML_DIR, fileName);

  let data;
  try {
    data = yaml.load(fs.readFileSync(yamlPath, 'utf8'));
    if (!data || typeof data !== 'object') continue;
  } catch (e) {
    console.warn(`  Skipping ${slug}: ${e.message}`);
    continue;
  }

  // Check for analysis — first in yc_companies/<slug>/analysis.md, then already-copied public/analysis
  const analysisFromDir = path.join(YC_DIR, slug, 'analysis.md');
  const analysisInPublic = path.join(ANALYSIS_DIR, `${slug}.md`);
  let hasAnalysis = false;

  if (fs.existsSync(analysisFromDir)) {
    fs.copyFileSync(analysisFromDir, analysisInPublic);
    hasAnalysis = true;
    analysisCount++;
  } else if (fs.existsSync(analysisInPublic)) {
    hasAnalysis = true;
  }

  const mi = data.market_industries;
  const primaryIndustry = mi?.primary ? String(mi.primary) : null;
  const secondaryIndustry = mi?.secondary ? String(mi.secondary) : null;

  companies.push({
    slug: String(data.slug || slug),
    name: String(data.name || slug),
    tagline: data.tagline ? String(data.tagline).trim() : null,
    description: data.description ? String(data.description).trim() : null,
    batch: data.batch ? String(data.batch) : null,
    batch_name: data.batch_name ? String(data.batch_name) : null,
    status: data.status ? String(data.status) : null,
    year_founded: typeof data.year_founded === 'number' ? data.year_founded : null,
    team_size: typeof data.team_size === 'number' ? data.team_size : null,
    location: data.location ? String(data.location) : null,
    city: data.city ? String(data.city) : null,
    country: data.country ? String(data.country) : null,
    market_industries: {
      primary: primaryIndustry,
      secondary: secondaryIndustry,
      segment: mi && mi.segment ? {
        l1: mi.segment.l1 || null,
        l2: mi.segment.l2 || null,
        l3: mi.segment.l3 || null,
        confidence: typeof mi.segment.confidence === 'number' ? mi.segment.confidence : null,
        adjacent: mi.segment.adjacent || null,
        rationale: mi.segment.rationale || null,
      } : null,
    },
    logo_url: data.meta?.small_logo_url ? String(data.meta.small_logo_url) : null,
    website: data.links?.website ? String(data.links.website) : null,
    linkedin: data.links?.linkedin ? String(data.links.linkedin) : null,
    twitter: data.links?.twitter ? String(data.links.twitter) : null,
    founders: Array.isArray(data.founders)
      ? data.founders.filter(Boolean).map(f => ({
          name: f?.name ? String(f.name) : '',
          role: f?.role ? String(f.role) : '',
          avatar: f?.avatar ? String(f.avatar) : null,
        }))
      : [],
    has_analysis: hasAnalysis,
    founder_fit: data.founder_fit && typeof data.founder_fit === 'object' ? data.founder_fit : null,
  });
}

fs.writeFileSync(
  path.join(PUBLIC_DIR, 'companies.json'),
  JSON.stringify(companies)
);

console.log(`Done: ${companies.length} companies, ${analysisCount} newly copied analyses`);
console.log(`Output: ${PUBLIC_DIR}`);
