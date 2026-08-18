const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const outputDir = path.join(root, 'outputs', 'ai_market_cartography');
const source = JSON.parse(fs.readFileSync(path.join(outputDir, 'market_cartography_working.json'), 'utf8'));

function cleanAssignment(a) {
  const { _primary_scores, _leaf_score, _leaf_margin, ...clean } = a;
  return {
    ...clean,
    confidence_band: clean.confidence >= 0.8 ? 'High' : clean.confidence >= 0.65 ? 'Medium' : 'Low',
  };
}

const assignments = source.assignments.map(cleanAssignment);
const publicResult = {
  metadata: {
    ...source.metadata,
    confidence_bands: { high: '0.80–0.90', medium: '0.65–0.79', low: '0.50–0.64' },
    methodology: 'Corpus-wide rule-assisted classification using YC industries, company positioning, descriptions, and investment memos, followed by evidence review of ambiguous and adjacent cases.',
  },
  executive_summary: source.executive_summary,
  candidate_axes: source.candidate_axes,
  taxonomy: source.taxonomy,
  boundaries: source.boundaries,
  assignments,
  stats: source.stats,
  confidence_stats: source.confidence_stats,
  white_spaces: source.white_spaces,
  market_synthesis: source.market_synthesis,
};

const jsonPath = path.join(outputDir, 'ai_market_cartography.json');
fs.writeFileSync(jsonPath, JSON.stringify(publicResult, null, 2));

function mdCell(value) {
  return String(value ?? '')
    .replace(/\|/g, '\\|')
    .replace(/\r?\n/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function pct(value) { return `${(value * 100).toFixed(1)}%`; }
function stat(level, pathName) { return source.stats[level].find((x) => x.path === pathName); }

const lines = [];
lines.push(`# ${source.metadata.title}`);
lines.push('');
lines.push(`Generated ${source.metadata.generated_date} from ${source.metadata.company_count.toLocaleString()} companies. Evidence coverage: ${source.metadata.source_coverage.taglines.toLocaleString()} taglines, ${source.metadata.source_coverage.descriptions.toLocaleString()} descriptions, and ${source.metadata.source_coverage.company_memos.toLocaleString()} company memos.`);
lines.push('');
lines.push('## 1. Executive summary');
lines.push('');
lines.push(source.executive_summary);
lines.push('');
lines.push('The chosen primary axis is **customer and market locus**. It separates companies that may use the same models but face different buyers, budgets, distribution channels, regulatory constraints, and defensibility. Technical stack position is the secondary axis inside Enabling AI; buyer workflow or industry is the secondary axis elsewhere. Each company receives one best-home cluster and one adjacent cluster when the evidence supports overlap.');
lines.push('');
lines.push('Primary distribution:');
lines.push('');
lines.push('| Primary market | Companies | Share | Density |');
lines.push('|---|---:|---:|---|');
for (const row of source.stats.primary) lines.push(`| ${mdCell(row.path)} | ${row.count} | ${pct(row.share)} | ${row.density_signal} |`);

lines.push('');
lines.push('## 2. Candidate axes considered');
lines.push('');
lines.push('| Candidate axis | Structure | Why it works | Where it fails |');
lines.push('|---|---|---|---|');
for (const row of source.candidate_axes) {
  lines.push(`| ${mdCell(row.axis)} | ${mdCell(row.structure)} | ${mdCell(row.why_it_works)} | ${mdCell(row.where_it_fails)} |`);
}

lines.push('');
lines.push('## 3. Final market decomposition');
lines.push('');
for (const p of source.taxonomy) {
  const ps = stat('primary', p.primary);
  lines.push(`- **${p.primary}** — ${p.definition} (${ps?.count || 0}; ${pct(ps?.share || 0)})`);
  lines.push('');
  for (const s of p.children) {
    const secondaryPath = `${p.primary} > ${s.secondary}`;
    const ss = stat('secondary', secondaryPath);
    lines.push(`  - **${s.secondary}** — ${s.definition} (${ss?.count || 0}; ${pct(ss?.share || 0)})`);
    lines.push('');
    for (const [leaf, definition] of s.leaves) {
      const tertiaryPath = `${secondaryPath} > ${leaf}`;
      const ts = stat('tertiary', tertiaryPath);
      lines.push(`    - **${leaf}** — ${definition} (${ts?.count || 0}; ${pct(ts?.share || 0)})`);
    }
    lines.push('');
  }
}

lines.push('## 4. Boundary rules');
lines.push('');
for (const b of source.boundaries) {
  lines.push(`### ${b.primary}`);
  lines.push('');
  lines.push(`- **Included:** ${b.included}`);
  lines.push(`- **Excluded:** ${b.excluded}`);
  lines.push(`- **Fuzzy edges:** ${b.fuzzy_edges}`);
  lines.push(`- **Adjacent markets:** ${b.adjacent}`);
  lines.push(`- **Best-home rule:** ${b.rule}`);
  lines.push('');
}

lines.push('## 5. Company clustering table');
lines.push('');
lines.push(`All ${assignments.length.toLocaleString()} companies are assigned once. Confidence is deliberately conservative: High ≥ 0.80, Medium 0.65–0.79, Low < 0.65. The adjacent cluster records the strongest plausible overlap rather than duplicating the company.`);
lines.push('');
lines.push('| Slug | Company | Primary | Secondary | Tertiary | Confidence | Short rationale |');
lines.push('|---|---|---|---|---|---:|---|');
for (const a of assignments) {
  lines.push(`| ${mdCell(a.slug)} | ${mdCell(a.company_name)} | ${mdCell(a.primary_segment)} | ${mdCell(a.secondary_segment)} | ${mdCell(a.tertiary_segment)} | ${a.confidence.toFixed(2)} | ${mdCell(a.short_rationale)} |`);
}

lines.push('');
lines.push('## 6. Cluster summary statistics');
lines.push('');
lines.push('### Secondary segments');
lines.push('');
lines.push('| Segment | Companies | Share | Density signal |');
lines.push('|---|---:|---:|---|');
for (const row of source.stats.secondary) lines.push(`| ${mdCell(row.path)} | ${row.count} | ${pct(row.share)} | ${row.density_signal} |`);
lines.push('');
lines.push('### Tertiary segments');
lines.push('');
lines.push('| Segment | Companies | Share | Density signal |');
lines.push('|---|---:|---:|---|');
for (const row of source.stats.tertiary) lines.push(`| ${mdCell(row.path)} | ${row.count} | ${pct(row.share)} | ${row.density_signal} |`);

lines.push('');
lines.push('### Confidence distribution');
lines.push('');
lines.push(`- High (≥0.80): ${source.confidence_stats.high_080_plus}`);
lines.push(`- Medium (0.65–0.79): ${source.confidence_stats.medium_065_079}`);
lines.push(`- Low (<0.65): ${source.confidence_stats.low_below_065}`);

lines.push('');
lines.push('## 7. White spaces and ambiguity');
lines.push('');
lines.push('### Sparse but strategically important');
lines.push('');
lines.push('| Segment | Companies | Interpretation |');
lines.push('|---|---:|---|');
for (const row of source.white_spaces) lines.push(`| ${mdCell(row.segment)} | ${row.count} | ${mdCell(row.interpretation)} |`);

lines.push('');
lines.push('### Most crowded tertiary clusters');
lines.push('');
lines.push('| Segment | Companies | Share |');
lines.push('|---|---:|---:|');
for (const row of source.market_synthesis.crowded) lines.push(`| ${mdCell(row.segment)} | ${row.count} | ${pct(row.share)} |`);

lines.push('');
lines.push('### Emerging markets');
lines.push('');
for (const row of source.market_synthesis.emerging) lines.push(`- **${row.segment} (${row.count}):** ${row.signal}`);

lines.push('');
lines.push('### Fuzzy boundaries');
lines.push('');
for (const item of source.market_synthesis.fuzzy_boundaries) lines.push(`- ${item}`);

lines.push('');
lines.push('## 8. Final takeaway');
lines.push('');
lines.push(source.market_synthesis.final_takeaway);
lines.push('');
lines.push('## Method and limitations');
lines.push('');
lines.push('The entire named universe was inspected through the list file, YC metadata, company positioning, and one memo per company. Classification is rule-assisted and evidence-reviewed, not a claim that fuzzy markets have mathematically true borders. Sparse public descriptions, pivots, and multi-product companies are reflected through lower confidence and the adjacent-cluster field. Counts describe this YC-derived dataset, not the total global AI market.');

const reportPath = path.join(outputDir, 'ai_market_cartography_report.md');
fs.writeFileSync(reportPath, `${lines.join('\n')}\n`);

const validPaths = new Set();
for (const p of source.taxonomy) for (const s of p.children) for (const [leaf] of s.leaves) validPaths.add(`${p.primary} > ${s.secondary} > ${leaf}`);
const errors = [];
if (assignments.length !== 1310) errors.push(`Expected 1310 assignments, got ${assignments.length}`);
if (new Set(assignments.map((a) => a.slug)).size !== assignments.length) errors.push('Duplicate company slugs found');
for (const a of assignments) {
  if (!validPaths.has(a.cluster_path)) errors.push(`Invalid path: ${a.slug} -> ${a.cluster_path}`);
  if (!(a.confidence >= 0.5 && a.confidence <= 0.9)) errors.push(`Confidence out of range: ${a.slug}`);
  if (!a.slug || !a.company_name || !a.primary_segment || !a.secondary_segment || !a.tertiary_segment || !a.short_rationale) errors.push(`Missing required field: ${a.slug || '(unknown)'}`);
}
if (source.stats.primary.reduce((n, x) => n + x.count, 0) !== assignments.length) errors.push('Primary counts do not reconcile');
if (source.stats.tertiary.reduce((n, x) => n + x.count, 0) !== assignments.length) errors.push('Tertiary counts do not reconcile');

const qa = [
  `Assignments: ${assignments.length}`,
  `Unique slugs: ${new Set(assignments.map((a) => a.slug)).size}`,
  `Valid taxonomy paths: ${validPaths.size}`,
  `Primary count total: ${source.stats.primary.reduce((n, x) => n + x.count, 0)}`,
  `Tertiary count total: ${source.stats.tertiary.reduce((n, x) => n + x.count, 0)}`,
  `Report bytes: ${fs.statSync(reportPath).size}`,
  `JSON bytes: ${fs.statSync(jsonPath).size}`,
  `Errors: ${errors.length}`,
  ...errors.slice(0, 100),
].join('\n');
fs.writeFileSync(path.join(outputDir, 'qa_summary.txt'), `${qa}\n`);
console.log(qa);
if (errors.length) process.exitCode = 1;
