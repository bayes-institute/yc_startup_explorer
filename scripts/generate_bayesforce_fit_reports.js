const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const outputDir = path.join(root, 'outputs', 'bayesforce_fit');

const REPORT_VERSION = 'bayesforce_fit_first_pass_v1';

const BAYESFORCE_LENS = [
  'Bayesforce should make organizations more capable, not merely add AI to a tool.',
  'Strong fit means the product carries organizational machinery: remembering, searching, coordinating, updating, following up, synthesizing, routing, or making decisions/action easier.',
  'Strong fit also means the workflow can improve without asking people to relearn their jobs, and each deployment can make the next improvement easier.',
  'Founder-fit is necessary but not sufficient: developer utilities, content tools, vertical point solutions, and generic AI infrastructure can be good businesses while still being weak Bayesforce fits.',
];

const BASE_BY_L3 = {
  'Enterprise Agents & AI Coworkers': 96,
  'General Workflow & Back Office': 94,
  'Meetings, Documents & Collaboration': 92,
  'Retrieval, Memory & Knowledge': 90,
  'Search, Research & Analytics': 88,
  'Customer Support & Success': 86,
  'Finance, Accounting & Procurement': 84,
  'Sales & Prospecting': 82,
  'HR, Recruiting & Workforce': 78,
  'Workforce & Skills Training': 74,
  'Data Pipelines & Transformation': 70,
  'Evaluation, Observability & FinOps': 68,
  'DevOps, SRE & IT Operations': 64,
  'AI Security, Safety & Governance': 62,
  'Voice & Speech Infrastructure': 60,
  'Testing, Quality & App Security': 58,
  'Institutional Learning & Teaching': 56,
  'Inference, Serving & MLOps': 54,
  'Marketing, Advertising & Growth': 48,
  'Logistics, Supply Chain & Fleet': 46,
  'Manufacturing, Quality & Maintenance': 44,
  'Construction & Field Operations': 42,
  'Retail & E-commerce Operations': 40,
  'Content, Design & Media Production': 38,
  'Coding, Build & Documentation': 36,
  'Restaurants, Hospitality & Travel': 34,
};

const ORG_MACHINERY_PATTERNS = [
  /\bworkflow\b/, /\bworkflows\b/, /\boperations\b/, /\bback[- ]office\b/, /\benterprise\b/,
  /\binternal\b/, /\bknowledge\b/, /\bdocuments?\b/, /\bmeetings?\b/, /\bcrm\b/,
  /\bcustomer support\b/, /\bcustomer success\b/, /\bsales\b/, /\bprospecting\b/,
  /\bfollow[- ]?up\b/, /\bcoordinate\b/, /\bcoordination\b/, /\bapproval\b/, /\bapprovals\b/,
  /\btasks?\b/, /\bagents?\b/, /\bcoworkers?\b/, /\bautomate\b/, /\bautomation\b/,
  /\breporting\b/, /\banalytics\b/, /\bresearch\b/, /\bsearch\b/, /\bsynthesize\b/,
  /\btriage\b/, /\brouting\b/, /\bprocurement\b/, /\bfinance\b/, /\bhr\b/, /\brecruiting\b/,
];

const POINT_TOOL_PATTERNS = [
  /\bmobile apps?\b/, /\bapp builder\b/, /\bbuild apps?\b/, /\breact native\b/, /\bcode generation\b/,
  /\bcoding\b/, /\bdeveloper tools?\b/, /\bapi\b/, /\bsdk\b/, /\btesting\b/, /\bappsec\b/,
  /\bad creative\b/, /\bmarketing creative\b/, /\bcontent generation\b/, /\bimage generation\b/,
  /\be[- ]commerce\b/, /\bfashion\b/, /\bcatalog\b/, /\bwarehouse\b/, /\bfleet\b/, /\blogistics\b/,
  /\bconstruction\b/, /\bjobsite\b/, /\bmanufacturing\b/, /\bfactory\b/, /\bplant\b/,
  /\brestaurant\b/, /\bhospitality\b/,
];

const BAYESFORCE_CORE_L3 = new Set([
  'Enterprise Agents & AI Coworkers',
  'General Workflow & Back Office',
  'Meetings, Documents & Collaboration',
  'Retrieval, Memory & Knowledge',
  'Search, Research & Analytics',
  'Customer Support & Success',
  'Finance, Accounting & Procurement',
  'Sales & Prospecting',
  'HR, Recruiting & Workforce',
]);

const INFRASTRUCTURE_MAYBE_CAP_L3 = new Set([
  'Evaluation, Observability & FinOps',
  'Data Pipelines & Transformation',
  'DevOps, SRE & IT Operations',
  'AI Security, Safety & Governance',
  'Voice & Speech Infrastructure',
  'Testing, Quality & App Security',
  'Inference, Serving & MLOps',
]);

function clean(value) {
  return String(value ?? '').replace(/\s+/g, ' ').replace(/[^\x20-\x7E]/g, '').trim();
}

function countMatches(text, patterns) {
  return patterns.reduce((count, pattern) => count + (pattern.test(text) ? 1 : 0), 0);
}

function firstSentence(value) {
  const text = clean(value);
  if (!text) return '';
  const first = text.split(/(?<=[.!?])\s+/)[0] || text;
  return first.length > 180 ? `${first.slice(0, 177).trim()}...` : first;
}

function scoreCompany(company) {
  const segment = company.market_industries?.segment || {};
  const l1 = clean(segment.l1 || 'AI');
  const l2 = clean(segment.l2 || 'Unspecified');
  const l3 = clean(segment.l3 || 'Unspecified');
  const text = clean([
    company.name,
    company.tagline,
    company.description,
    ...(company.industries || []),
    segment.rationale,
    company.founder_fit?.one_line_reason,
    company.founder_fit?.suggested_wedge?.india_first_wedge,
    l1,
    l2,
    l3,
  ].join(' ')).toLowerCase();

  const base = BASE_BY_L3[l3] ?? (l1 === 'Horizontal Work' ? 62 : l1 === 'Enabling AI' ? 54 : 44);
  const machineryHits = countMatches(text, ORG_MACHINERY_PATTERNS);
  const pointToolHits = countMatches(text, POINT_TOOL_PATTERNS);
  let score = base + Math.min(12, machineryHits * 2) - Math.min(16, pointToolHits * 2);

  if (BAYESFORCE_CORE_L3.has(l3)) score += 6;
  if (l1 === 'Horizontal Work') score += 4;
  if (l1 === 'Enabling AI' && /governance|observability|evaluation|memory|knowledge|data pipeline|mlops/.test(text)) score += 5;
  if (/people|teams|organization|companies|employees|managers|operators|leaders/.test(text)) score += 4;
  if (/consumer|creator|game|personal/.test(text)) score -= 12;
  if (/build mobile apps|generate apps|custom react native|developer productivity|codebase|test generation/.test(text)) score -= 10;
  if (/retail|e-commerce|construction|manufacturing|logistics|restaurant|hospitality/.test(text) && !/back[- ]office|workflow|knowledge|documents|coordination/.test(text)) score -= 8;
  if (INFRASTRUCTURE_MAYBE_CAP_L3.has(l3)) score = Math.min(score, 77);

  score = Math.max(0, Math.min(100, Math.round(score)));

  let verdict = 'maybe';
  if (score >= 78) verdict = 'surely';
  if (score < 56) verdict = 'definitely_no';

  const reason = makeReason({ company, l1, l2, l3, text, machineryHits, pointToolHits, score, verdict });
  const wedge = makeWedge({ l3, verdict });
  return { verdict, score, reason, wedge };
}

function makeReason({ company, l1, l2, l3, machineryHits, pointToolHits, score, verdict }) {
  if (verdict === 'surely') {
    return `${company.name} fits Bayesforce because ${l3} is about organizational machinery, not AI spectacle: it helps teams remember, coordinate, analyze, follow up, or execute work faster inside existing operating rhythms.`;
  }
  if (verdict === 'maybe') {
    return `${company.name} could fit Bayesforce only if reframed from a ${l2} point solution into a repeatable organizational capability. The founder-fit is real, but the Bayesforce connection is conditional rather than obvious.`;
  }
  if (pointToolHits > machineryHits) {
    return `${company.name} is founder-fit but weak Bayesforce-fit: it reads more like a point tool or vertical product than a system that carries the machinery of an organization.`;
  }
  return `${company.name} is founder-fit, but ${l1} / ${l2} / ${l3} does not naturally express Bayesforce's belief strongly enough at this stage. Score ${score} is below the bar for the current vision.`;
}

function makeWedge({ l3, verdict }) {
  if (verdict === 'surely') {
    return `Use ${l3} as a proof that Bayesforce can remove invisible coordination, information, and execution drag from a real enterprise workflow.`;
  }
  if (verdict === 'maybe') {
    return `Pursue only if the first customer story is about organizational adaptation or operating leverage, not about selling another narrow AI feature.`;
  }
  return `Keep outside Bayesforce for now; it may be a good standalone startup idea, but it would dilute the current belief-led narrative.`;
}

function segmentPath(company) {
  const s = company.market_industries?.segment || {};
  return [s.l1, s.l2, s.l3].filter(Boolean).map(clean).join(' > ') || 'Unspecified';
}

function escapeMd(value) {
  return clean(value).replace(/\|/g, '\\|');
}

function groupCounts(rows) {
  const map = new Map();
  for (const row of rows) {
    const key = segmentPath(row.company);
    map.set(key, (map.get(key) || 0) + 1);
  }
  return [...map.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
}

function mdTable(rows) {
  const lines = [
    '| Company | Batch | Status | AI segment | What it does | Founder score | Bayesforce score | Why | Bayesforce wedge |',
    '|---|---:|---|---|---|---:|---:|---|---|',
  ];
  for (const row of rows) {
    const c = row.company;
    lines.push([
      `[${escapeMd(c.name)}](../../yc_company_yamls/${c.slug}.yaml)`,
      escapeMd(c.batch || ''),
      escapeMd(c.status || ''),
      escapeMd(segmentPath(c)),
      escapeMd(firstSentence(c.tagline || c.description || '')),
      c.founder_fit?.fit_score ?? '',
      row.bayesforce.score,
      escapeMd(row.bayesforce.reason),
      escapeMd(row.bayesforce.wedge),
    ].join(' | '));
  }
  return lines.join('\n');
}

function makeReport({ title, rows, allCount, interpretation }) {
  const segmentLines = groupCounts(rows).map(([segment, count]) => `| ${escapeMd(segment)} | ${count} |`);
  const sorted = [...rows].sort((a, b) => b.bayesforce.score - a.bayesforce.score || a.company.name.localeCompare(b.company.name));
  return [
    `# ${title}`,
    '',
    `Report version: ${REPORT_VERSION}`,
    '',
    `Companies in this bucket: ${rows.length} of ${allCount} founder-fit AI companies.`,
    '',
    '## Bayesforce Lens',
    '',
    ...BAYESFORCE_LENS.map(line => `- ${line}`),
    '',
    '## Brutally Honest Interpretation',
    '',
    interpretation,
    '',
    '## Segment Distribution',
    '',
    '| AI segment | Companies |',
    '|---|---:|',
    ...segmentLines,
    '',
    '## Company Analysis',
    '',
    mdTable(sorted),
    '',
  ].join('\n');
}

const candidates = [];
for (const fileName of fs.readdirSync(yamlRoot).filter(name => name.endsWith('.yaml')).sort()) {
  const filePath = path.join(yamlRoot, fileName);
  const company = yaml.load(fs.readFileSync(filePath, 'utf8')) || {};
  if (company.market_industries?.primary !== 'AI') continue;
  if (company.founder_fit?.verdict !== 'definitely_yes') continue;
  company.slug = clean(company.slug || fileName.replace(/\.yaml$/, ''));
  candidates.push({ company, bayesforce: scoreCompany(company) });
}

if (candidates.length !== 909) {
  throw new Error(`Expected 909 founder-fit AI companies; found ${candidates.length}.`);
}

const buckets = {
  surely: candidates.filter(row => row.bayesforce.verdict === 'surely'),
  maybe: candidates.filter(row => row.bayesforce.verdict === 'maybe'),
  definitely_no: candidates.filter(row => row.bayesforce.verdict === 'definitely_no'),
};

fs.mkdirSync(outputDir, { recursive: true });

fs.writeFileSync(
  path.join(outputDir, 'surely_fits_bayesforce.md'),
  makeReport({
    title: 'Surely Fits Bayesforce',
    rows: buckets.surely,
    allCount: candidates.length,
    interpretation: 'These are the ideas I would allow into the center of Bayesforce. They are not merely AI tools; they touch the work graph of an organization: knowledge, coordination, follow-up, internal operations, customer operations, finance, HR, research, meetings, and agentic execution. If Bayesforce needs a first product family, this is the richest hunting ground.',
  }),
  'utf8',
);

fs.writeFileSync(
  path.join(outputDir, 'maybe_fits_bayesforce.md'),
  makeReport({
    title: 'Maybe Fits Bayesforce',
    rows: buckets.maybe,
    allCount: candidates.length,
    interpretation: 'These are strategically dangerous in the useful way: some could become Bayesforce if the customer story is organizational adaptation, but many could also collapse into narrow SaaS, technical plumbing, or vertical workflow software. The right move is not to reject them blindly, but to demand a sharper Bayesforce narrative before including them.',
  }),
  'utf8',
);

fs.writeFileSync(
  path.join(outputDir, 'definitely_no_bayesforce_fit.md'),
  makeReport({
    title: 'Definitely No Bayesforce Fit Despite Founder Fit',
    rows: buckets.definitely_no,
    allCount: candidates.length,
    interpretation: 'These may still be good companies for you to build, but they do not belong under Bayesforce at the current belief stage. A great founder would protect the center of gravity: Bayesforce should not become a bag of AI developer tools, vertical point solutions, content utilities, or industry-specific SaaS just because the founder can execute them.',
  }),
  'utf8',
);

console.log(`Analyzed ${candidates.length} founder-fit AI companies.`);
console.log(`surely=${buckets.surely.length}, maybe=${buckets.maybe.length}, definitely_no=${buckets.definitely_no.length}`);
console.log(`Output: ${outputDir}`);
