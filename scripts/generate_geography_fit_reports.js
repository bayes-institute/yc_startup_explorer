const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const sourceReport = path.join(root, 'outputs', 'bayesforce_fit', 'surely_fits_bayesforce.md');
const outputDir = path.join(root, 'outputs', 'geography_fit');
const REPORT_VERSION = 'geography_relevance_v1';

const CORE_SEGMENTS = new Set([
  'Sales & Prospecting',
  'Finance, Accounting & Procurement',
  'Customer Support & Success',
  'Search, Research & Analytics',
  'HR, Recruiting & Workforce',
  'General Workflow & Back Office',
  'Enterprise Agents & AI Coworkers',
  'Retrieval, Memory & Knowledge',
  'Meetings, Documents & Collaboration',
]);

const DANGER_PATTERNS = [
  /\b(?:us|u\.s\.?|american|america)\b[^.]{0,70}\b(?:government|federal|state|county|municipal|public sector|agency|defen[cs]e|military)\b/,
  /\b(?:government|federal|state|county|municipal|public sector|agency|defen[cs]e|military)\b[^.]{0,70}\b(?:us|u\.s\.?|american|america)\b/,
  /\b(?:medicare|medicaid|fhir|hl7|clinical trial|clinical workflow|patient care|patient engagement|hospital|doctor|physician|nurse|medical device|diagnosis|therapy|pharma|biotech|wet lab)\b/,
  /\bhipaa\b(?=[^.]{0,40}\b(?:health|medical|patient|clinical|hospital)\b)|\b(?:health|medical|patient|clinical|hospital)\b[^.]{0,40}\bhipaa\b/,
  /\b(?:irs|401\s*\(?k\)?|workers'? compensation|workers'? comp|us tax|state tax|property tax|sales tax filing|tax return filing|tax preparation)\b/,
  /\b(?:immigration|visa|citizenship|asylum|litigation|court case|law firm|legal case|personal injury|tenant rights|eviction)\b/,
  /\b(?:mortgage|home insurance|auto insurance|car insurance|health insurance|insurance claims|insurance underwriting)\b/,
  /\b(?:us housing|american housing|us healthcare|american healthcare|us school district|college admissions|k\s*-?12 district)\b/,
  /\b(?:building code|osha|construction permit|planning permit|zoning|title insurance|escrow)\b/,
  /\b(?:us-specific|specific to the us|specific to us|american employers|us employers)\b/,
];

const REGIONAL_LOCALIZATION_PATTERNS = [
  /\b(?:india|indian|bharat|emerging econom(?:y|ies)|developing countr(?:y|ies)|southeast asia|south east asia|latam|latin america|mena|middle east|arabic|hindi|multilingual|local language|local currency|cross[- ]border)\b/,
  /\b(?:gst|upi|whatsapp|sms|ivr|telephony|call center|bank transfer|invoice|tax|payroll|benefits|compliance|data residency|on[- ]prem|offline|low bandwidth)\b/,
];

const INTEGRATION_PATTERNS = [
  /\b(?:sap|oracle|workday|salesforce|hubspot|snowflake|databricks|aws|azure|gcp|erp|crm|ats|hris)\b/,
];

const TECHNICAL_INFRA_PATTERNS = [
  /\b(?:database|api|sdk|infrastructure|context layer|embedding|embeddings|vector database|open source|developer tool|model serving|runtime|mlops|observability|evaluation|data pipeline|inference|platform for ai)\b/,
];

const LOCAL_WORKFLOW_PATTERNS = [
  /\b(?:tax|tax credits?|tax prep|tax preparation|tax calculator|tax compliance|payroll|benefits|state compliance|sales tax|corporate tax|accounting|bookkeeping|billing|payments?|invoice|insurance|mortgage|lending|credit underwriting|law firm|medical|healthcare|clinical|government|public sector|real estate|property)\b/,
];

const VOICE_RAIL_PATTERNS = [
  /\b(?:voice|phone|texting|sms|ivr|telephony|call center|contact center|multilingual)\b/,
];

const NETWORK_OR_PHYSICAL_PATTERNS = [
  /\b(?:marketplace|network of|on[- ]demand|staffing|labou?r|fulfillment|delivery|last[- ]mile|fleet|warehouse|in[- ]store|physical|field service|home service|tradespeople|construction|manufacturing|factory|retail store|restaurant|hospitality)\b/,
];

const CONSUMER_OR_LOW_ARPU_PATTERNS = [
  /\b(?:consumer|personal|creator|influencer|dating|social network|parents?|children|kids|students?|gam(?:e|ing)|travel|tourism|hotel|restaurant|fashion|photo studio|ecommerce|e-commerce)\b/,
];

const DOMAIN_HEAVY_BUT_NOT_ALWAYS_DANGER = [
  /\b(?:legal|law|health|medical|education|school|construction|insurance|finance|accounting|tax|payroll|security|manufacturing)\b/,
];

function clean(value) {
  return String(value ?? '')
    .replace(/\s+/g, ' ')
    .replace(/[^\x20-\x7E]/g, '')
    .trim();
}

function countMatches(text, patterns) {
  return patterns.reduce((count, pattern) => count + (pattern.test(text) ? 1 : 0), 0);
}

function firstSentence(value, max = 220) {
  const text = clean(value);
  if (!text) return 'No usable product description was available.';
  const first = text.split(/(?<=[.!?])\s+/)[0] || text;
  return first.length > max ? `${first.slice(0, max - 3).trim()}...` : first;
}

function segmentPath(company) {
  const s = company.market_industries?.segment || {};
  return [s.l1, s.l2, s.l3].filter(Boolean).map(clean).join(' > ') || 'Unspecified';
}

function textFor(company) {
  const segment = company.market_industries?.segment || {};
  return clean([
    company.name,
    company.tagline,
    company.description,
    ...(company.industries || []),
    segment.l1,
    segment.l2,
    segment.l3,
    segment.rationale,
  ].join(' ')).toLowerCase();
}

function buyerFor(l3, text) {
  if (l3 === 'Sales & Prospecting') return 'Revenue leaders, sales operations, account executives and B2B founders.';
  if (l3 === 'Finance, Accounting & Procurement') return 'CFOs, controllers, finance operations, procurement and shared-services leaders.';
  if (l3 === 'Customer Support & Success') return 'Heads of support, customer success, operations and contact-center leaders.';
  if (l3 === 'Search, Research & Analytics') return 'Business-unit leaders, analysts, consultants, research teams and strategy groups.';
  if (l3 === 'HR, Recruiting & Workforce') return 'Talent acquisition, HR operations, staffing and workforce-planning leaders.';
  if (l3 === 'General Workflow & Back Office') return 'Operations heads, shared-services leaders and business-unit owners.';
  if (l3 === 'Enterprise Agents & AI Coworkers') return 'COOs, transformation leaders and teams that own cross-functional operations.';
  if (l3 === 'Retrieval, Memory & Knowledge') return 'Knowledge-management, IT, data and transformation teams; often an enterprise platform buyer.';
  if (l3 === 'Meetings, Documents & Collaboration') return 'Sales, consulting, operations, legal and knowledge-work teams.';
  if (/developer|engineering|code|data|model|security|observability|testing|infrastructure/i.test(text)) return 'Engineering, platform, data or security leaders.';
  return 'The functional owner of the workflow described by the company.';
}

function wedgeFor(l3, text) {
  if (l3 === 'Sales & Prospecting') return 'Sell a narrow lead-research, qualification or follow-up pilot to Mumbai/Pune B2B firms, IT services companies or SaaS teams.';
  if (l3 === 'Finance, Accounting & Procurement') return 'Start with one reconciliation, reporting, invoice or approval workflow in a Mumbai/Pune finance or shared-services team.';
  if (l3 === 'Customer Support & Success') return 'Pilot on a high-volume support queue for an Indian SaaS, fintech, commerce or services company, measuring resolution time and deflection.';
  if (l3 === 'Search, Research & Analytics') return 'Automate one recurring research or management-reporting workflow for a consulting, BFSI, technology or enterprise team.';
  if (l3 === 'HR, Recruiting & Workforce') return 'Target recruiting operations or internal HR service delivery in a growth company, with a measurable time-to-hire or productivity outcome.';
  if (l3 === 'General Workflow & Back Office') return 'Run a paid workflow audit and implementation sprint around one repetitive back-office process.';
  if (l3 === 'Enterprise Agents & AI Coworkers') return 'Choose one cross-functional operating rhythm, connect the existing systems and prove fewer handoffs or faster cycle time.';
  if (l3 === 'Retrieval, Memory & Knowledge') return 'Begin as a knowledge or document workflow for one Indian enterprise team; avoid selling infrastructure before proving a business outcome.';
  if (l3 === 'Meetings, Documents & Collaboration') return 'Pick one recurring meeting-to-decision or document-to-action workflow for an English-speaking enterprise team.';
  if (text.includes('developer')) return 'Only test with a reachable engineering team that can pay for a measurable reduction in delivery or incident cost.';
  return 'Start with a paid diagnostic for one local buyer and verify that the workflow is budgeted before productizing it.';
}

function classify(company) {
  const l3 = clean(company.market_industries?.segment?.l3 || '');
  const text = textFor(company);
  const dangerHits = countMatches(text, DANGER_PATTERNS);
  const networkHits = countMatches(text, NETWORK_OR_PHYSICAL_PATTERNS);
  const consumerHits = countMatches(text, CONSUMER_OR_LOW_ARPU_PATTERNS);
  const domainHits = countMatches(text, DOMAIN_HEAVY_BUT_NOT_ALWAYS_DANGER);
  const regionalHits = countMatches(text, REGIONAL_LOCALIZATION_PATTERNS);
  const integrationHits = countMatches(text, INTEGRATION_PATTERNS);
  const technicalInfraHits = countMatches(text, TECHNICAL_INFRA_PATTERNS);
  const localWorkflowHits = countMatches(text, LOCAL_WORKFLOW_PATTERNS);
  const voiceRailHits = countMatches(text, VOICE_RAIL_PATTERNS);
  const descriptionEvidence = clean(company.description).length;
  const foreignRegionTax = /\b(?:mexic|latam|latin america)\b/.test(text) && /\b(?:tax|accounting|bookkeeping|financial statements|turbotax)\b/.test(text);
  const explicitForeignTax = foreignRegionTax || /\b(?:us tax|american tax|sales tax|state tax|tax credits?|irs|401\s*\(?k\)?|state compliance)\b/.test(text);
  const genericProduct = /\b(?:workflow|operations|automation|knowledge|research|analytics|support|sales|recruiting|documents?|coordination|back office|customer success|finance operations)\b/.test(text);
  const core = CORE_SEGMENTS.has(l3);

  let verdict = 'inspiration';
  let indianPay = 'conditional';
  let localization = 'medium';
  let confidence = 'medium';
  let reason;
  let adaptation;
  let risk;

  if (dangerHits > 0 || explicitForeignTax) {
    verdict = 'danger';
    indianPay = 'unlikely';
    localization = 'high';
    confidence = dangerHits > 1 ? 'high' : 'medium';
    const dangerBasis = explicitForeignTax
      ? 'a foreign tax, accounting or jurisdiction-specific system'
      : /\b(?:visa|immigration|citizenship|permit)\b/.test(text)
        ? 'immigration, visa or permit administration'
        : /\b(?:law firm|legal case|litigation|court)\b/.test(text)
          ? 'a legal-services market and professional workflow'
          : /\b(?:medicare|medicaid|health insurance|clinical|patient|hospital|medical)\b/.test(text)
            ? 'a healthcare, reimbursement or clinical system'
            : 'a regulated, institutional or geography-specific context';
    reason = `The core value proposition is tied to ${dangerBasis} that cannot be carried into India by simply translating the interface.`;
    adaptation = 'Would require an India-specific legal, regulatory, data, partner or operating model, plus a domain expert who understands the local system.';
    risk = 'The product may solve a real problem abroad while having no equivalent Indian budget owner, or it may require approvals and local trust that a solo technical founder cannot cheaply obtain.';
  } else if (
    core &&
    descriptionEvidence >= 100 &&
    regionalHits === 0 &&
    networkHits === 0 &&
    consumerHits === 0 &&
    technicalInfraHits === 0 &&
    voiceRailHits === 0 &&
    localWorkflowHits === 0 &&
    domainHits <= 1 &&
    genericProduct
  ) {
    verdict = 'universal';
    indianPay = 'yes';
    localization = 'low';
    confidence = 'high';
    const universalProof = {
      'Sales & Prospecting': 'Indian B2B companies already research prospects, qualify leads and follow up with accounts',
      'Customer Support & Success': 'Indian SaaS, services, fintech and commerce companies already run support and customer-success queues',
      'Search, Research & Analytics': 'Indian consulting, BFSI, technology and enterprise teams already search, synthesize and report on business information',
      'Finance, Accounting & Procurement': 'Indian finance and shared-services teams already reconcile, report, approve and control operating spend',
      'Meetings, Documents & Collaboration': 'Indian knowledge workers already turn meetings, spreadsheets and documents into decisions and follow-up work',
      'Enterprise Agents & AI Coworkers': 'Indian organizations already carry cross-functional coordination and repetitive operating work across teams',
    }[l3] || 'Indian organizations already perform the described workflow';
    reason = `${universalProof}. The buyer and the value metric are recognizable in Mumbai/Pune, and the core product can travel with configuration rather than a new business model.`;
    adaptation = 'Mostly Indian references, local pricing, integrations and implementation support; the underlying workflow and value metric should remain intact.';
    risk = 'The main risk is not geography. It is crowded competition, trust, data access and proving ROI quickly enough for the first buyer to pay.';
  } else if (
    core &&
    descriptionEvidence >= 100 &&
    regionalHits === 0 &&
    networkHits === 0 &&
    consumerHits === 0 &&
    technicalInfraHits === 0 &&
    voiceRailHits === 0 &&
    localWorkflowHits === 0 &&
    domainHits <= 1 &&
    genericProduct
  ) {
    verdict = 'universal';
    indianPay = 'yes';
    localization = 'low_to_medium';
    confidence = 'medium';
    reason = 'The pain is common across serious organizations, and Indian teams in Mumbai/Pune should recognize the job to be done. Some integration or buying-context changes are expected, but they do not appear to change the product thesis.';
    adaptation = 'Adapt connectors, language or pricing and sell through a narrow paid pilot; do not assume the foreign packaging or sales motion transfers unchanged.';
    risk = 'Indian buyers may prefer services, incumbents or internal workarounds at first, so the product must prove a material operational or revenue outcome.';
  } else if (networkHits > 0 || consumerHits > 0 || regionalHits >= 2 || technicalInfraHits > 0 || voiceRailHits > 0 || localWorkflowHits > 0 || domainHits >= 2 || !core) {
    verdict = 'inspiration';
    indianPay = 'conditional';
    localization = regionalHits >= 2 || networkHits > 0 ? 'high' : technicalInfraHits > 0 ? 'medium' : 'medium_to_high';
    confidence = regionalHits >= 2 || networkHits > 0 ? 'high' : 'medium';
    const inspirationFlags = [];
    if (technicalInfraHits > 0) inspirationFlags.push('it is infrastructure or a developer/platform sale rather than a direct operating workflow');
    if (networkHits > 0) inspirationFlags.push('it depends on a local network, physical operation or labor market');
    if (regionalHits > 0) inspirationFlags.push('the description signals country, language, currency, tax, payroll or communication-rail adaptation');
    if (voiceRailHits > 0) inspirationFlags.push('voice, phone, SMS or contact-center behavior may depend on local telecom, language and consent rules');
    if (localWorkflowHits > 0) inspirationFlags.push('the workflow touches a local professional, legal, tax, payroll, accounting or sector operating model');
    if (consumerHits > 0) inspirationFlags.push('the economics or distribution may depend on consumer behavior rather than an enterprise budget');
    if (descriptionEvidence < 100) inspirationFlags.push('the YAML description is too sparse to prove Indian willingness to pay');
    if (inspirationFlags.length === 0) inspirationFlags.push('the buyer, market maturity or product packaging is not evidenced strongly enough for a clean clone');
    reason = `The underlying problem may be real in India, but ${inspirationFlags.join('; ')}. The foreign product is therefore not a clean clone from the available evidence.`;
    if (technicalInfraHits > 0) {
      adaptation = 'Use the company as a technical reference, then attach the capability to one paid Mumbai/Pune business workflow. Sell measurable outcomes and implementation before selling infrastructure to a platform team.';
    } else if (networkHits > 0) {
      adaptation = 'Rebuild the local operating model: Indian partners, labor economics, service levels, language, distribution and city-level density must be validated before software is productized.';
    } else if (voiceRailHits > 0) {
      adaptation = 'Validate Indian telephony, consent, language, deliverability and escalation behavior with a narrow paid pilot before copying the foreign conversation flow.';
    } else if (localWorkflowHits > 0 || regionalHits > 0) {
      adaptation = 'Re-discover the Mumbai/Pune workflow, local incumbent, budget owner and compliance boundary; expect meaningful product and implementation changes.';
    } else if (descriptionEvidence < 100) {
      adaptation = 'Treat this as a hypothesis only. Interview Mumbai/Pune buyers and obtain a paid design-partner commitment before building.';
    } else {
      adaptation = 'Use the company as a problem signal. Re-discover the Mumbai/Pune workflow, find the local budget owner, and redesign the first wedge around Indian systems and willingness to pay.';
    }
    risk = technicalInfraHits > 0
      ? 'Indian engineering teams may adopt the technology but not pay enough for an independent layer; the product needs a differentiated business outcome and a reachable distribution channel.'
      : networkHits > 0
        ? 'A locally valid product can still fail if density, trust, fulfillment or unit economics do not work in the first city.'
        : 'The idea can look obviously useful while the reachable Indian buyer either pays too little, expects heavy customization, or solves it through people and informal processes.';
  } else {
    verdict = 'inspiration';
    indianPay = 'unknown';
    localization = 'medium';
    confidence = 'low';
    reason = 'The description does not provide enough evidence that Indian customers would buy the product in its current form. The problem is worth keeping on the radar, but calling it universal would be overconfidence.';
    adaptation = 'Interview Mumbai/Pune buyers before building; identify the exact local workflow, incumbent substitute and budget line.';
    risk = 'The product may depend on a more mature market, a different price-to-labor ratio or a distribution channel that is not available locally.';
  }

  const globalPath = verdict === 'universal'
    ? 'India can be the first beachhead; the same workflow should support UAE, UK and other markets through connector, language and compliance configuration.'
    : verdict === 'inspiration'
      ? 'A global path is plausible only after choosing a country-specific wedge; India, UAE and the UK should be treated as separate operating contexts, not one market.'
      : 'Global ambition does not rescue the India-first thesis; enter this space only with a local domain partner, a different initial geography, or a clearly different product.';

  const evidence = [
    `Bayesforce segment: ${l3 || 'unspecified'}`,
    `Description signals: ${firstSentence(company.tagline || company.description, 180)}`,
    `Geography flags: ${dangerHits || explicitForeignTax ? `high-risk ${dangerHits + (explicitForeignTax ? 1 : 0)}` : 'no direct high-risk flag'}; regional localization ${regionalHits}; integrations ${integrationHits}; infrastructure ${technicalInfraHits}; local workflow ${localWorkflowHits}; voice rails ${voiceRailHits}; network/physical ${networkHits}; consumer/low-ARPU ${consumerHits}`,
  ];

  return {
    verdict,
    indianPay,
    localization,
    confidence,
    reason,
    adaptation,
    risk,
    globalPath,
    buyer: buyerFor(l3, text),
    wedge: wedgeFor(l3, text),
    evidence,
  };
}

function escapeMd(value) {
  return clean(value).replace(/\|/g, '\\|');
}

function parseSourceSlugs() {
  const source = fs.readFileSync(sourceReport, 'utf8');
  return [...source.matchAll(/\]\(\.\.\/\.\.\/yc_company_yamls\/([^\)]+)\.yaml\)/g)].map(match => match[1]);
}

function loadCandidates() {
  const slugs = parseSourceSlugs();
  if (slugs.length !== 453 || new Set(slugs).size !== 453) {
    throw new Error(`Expected 453 unique source companies; found ${slugs.length} entries.`);
  }
  return slugs.map(slug => {
    const filePath = path.join(yamlRoot, `${slug}.yaml`);
    const company = yaml.load(fs.readFileSync(filePath, 'utf8')) || {};
    company.slug = slug;
    return { company, geography: classify(company) };
  });
}

function counts(rows, key) {
  const map = new Map();
  for (const row of rows) {
    const value = key(row) || 'Unspecified';
    map.set(value, (map.get(value) || 0) + 1);
  }
  return [...map.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
}

function report({ title, rows, interpretation, generalRisk, generalAdaptation, generalExpansion }) {
  const segmentLines = counts(rows, row => segmentPath(row.company))
    .map(([segment, count]) => `| ${escapeMd(segment)} | ${count} |`);
  const payLines = counts(rows, row => row.geography.indianPay)
    .map(([pay, count]) => `| ${pay} | ${count} |`);
  const sorted = [...rows].sort((a, b) => a.company.name.localeCompare(b.company.name));
  const columnDefinitions = [
    { header: 'Company', value: ({ company: c }) => escapeMd(c.name) },
    { header: 'Batch', value: ({ company: c }) => escapeMd(c.batch || '') },
    { header: 'Status', value: ({ company: c }) => escapeMd(c.status || '') },
    { header: 'AI segment', value: ({ company: c }) => escapeMd(segmentPath(c)) },
    { header: 'What it does', value: ({ company: c }) => escapeMd(firstSentence(c.tagline || c.description)) },
    { header: 'India pay signal', value: ({ geography: g }) => g.indianPay },
    { header: 'Localization', value: ({ geography: g }) => g.localization },
    { header: 'Mumbai/Pune buyer', value: ({ geography: g }) => escapeMd(g.buyer) },
    { header: 'Why this class', value: ({ geography: g }) => escapeMd(g.reason) },
    { header: 'YAML', value: ({ company: c }) => `[source](../../yc_company_yamls/${c.slug}.yaml)` },
  ];
  const tableColumns = columnDefinitions.filter(column => new Set(sorted.map(row => column.value(row))).size > 1);
  if (tableColumns.length === 0) throw new Error(`No varying company-analysis columns remain for ${title}.`);
  const tableRows = sorted.map(row => tableColumns.map(column => column.value(row)));
  if (tableRows.some(row => row.length !== tableColumns.length)) {
    throw new Error(`Malformed company-analysis row generated for ${title}.`);
  }
  const table = [
    `| ${tableColumns.map(column => column.header).join(' | ')} |`,
    `| ${tableColumns.map(() => '---').join(' | ')} |`,
    ...tableRows.map(row => `| ${row.join(' | ')} |`),
  ].join('\n');

  const detailed = sorted.map(({ company: c, geography: g }) => [
    `### ${escapeMd(c.name)}`,
    '',
    `- **Product:** ${escapeMd(firstSentence(c.tagline || c.description, 300))}`,
    `- **Segment:** ${escapeMd(segmentPath(c))}`,
    `- **Indian customer pay:** ${g.indianPay}; **localization burden:** ${g.localization}; **confidence:** ${g.confidence}`,
    `- **Likely Mumbai/Pune buyer:** ${escapeMd(g.buyer)}`,
    `- **Why:** ${escapeMd(g.reason)}`,
    `- **What must change:** ${escapeMd(g.adaptation)}`,
    `- **First wedge:** ${escapeMd(g.wedge)}`,
    `- **Global implication:** ${escapeMd(g.globalPath)}`,
    `- **Primary risk:** ${escapeMd(g.risk)}`,
    `- **Evidence used:** ${g.evidence.map(escapeMd).join('; ')}`,
    `- **YAML:** [${escapeMd(c.slug)}.yaml](../../yc_company_yamls/${c.slug}.yaml)`,
    '',
  ].join('\n')).join('\n');

  return [
    `# ${title}`,
    '',
    `Report version: ${REPORT_VERSION}`,
    '',
    `Companies in this bucket: ${rows.length} of 453 companies that were classified as surely fitting Bayesforce.`,
    '',
    '## Decision Rule',
    '',
    interpretation,
    '',
    'Universal means the Indian problem and buyer are visible in Mumbai/Pune and the core product can transfer with limited configuration. Inspiration means the problem is useful to study but the business model, workflow, maturity, economics or localization may need to be redesigned. Danger means the India-first thesis is structurally unsafe without a local domain partner, a different geography or a different product.',
    '',
    'The company\'s YC headquarters is not treated as evidence of geographic fit. This is a first-pass problem-market analysis from the YAML description, not proof of Indian demand. "Indian customer pay: yes" means the buyer and ROI look plausible; it still requires paid validation.',
    '',
    '## Bayesforce Geography Lens',
    '',
    '- Mumbai/Pune is the first customer market; India is the first commercial context; UAE and the UK are later expansion contexts.',
    '- Universal is intentionally narrow. A known pain alone is insufficient if local tax, legal, language, payments, regulation, supply networks or willingness to pay change the product materially.',
    '- Low or medium localization is compatible with a consulting-first wedge. High localization is not automatically bad, but it is not a clone and should not be treated as one.',
    '',
    '## Indian Pay Signal',
    '',
    '| Signal | Companies |',
    '|---|---:|',
    ...payLines,
    '',
    '## Segment Distribution',
    '',
    '| AI segment | Companies |',
    '|---|---:|',
    ...segmentLines,
    '',
    '## Company Analysis',
    '',
    '## General Risk and Expansion Read',
    '',
    `- **General risk:** ${generalRisk}`,
    `- **General adaptation:** ${generalAdaptation}`,
    `- **Global expansion:** ${generalExpansion}`,
    '',
    table,
    '',
    '## Detailed Notes',
    '',
    detailed,
  ].join('\n');
}

const candidates = loadCandidates();
const buckets = {
  universal: candidates.filter(row => row.geography.verdict === 'universal'),
  inspiration: candidates.filter(row => row.geography.verdict === 'inspiration'),
  danger: candidates.filter(row => row.geography.verdict === 'danger'),
};

if (buckets.universal.length + buckets.inspiration.length + buckets.danger.length !== 453) {
  throw new Error('Geography buckets do not partition the 453 source companies.');
}

fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(path.join(outputDir, 'universal_class.md'), report({
  title: 'Universal Class: India-Ready Bayesforce Problems',
  rows: buckets.universal,
  interpretation: 'These are the only ideas in this pass that clear the conservative Universal bar. The underlying work exists in Indian organizations, a Mumbai/Pune buyer is plausible, and the core promise should survive without rebuilding the company around Indian-only rules. The first sale can still require implementation and trust-building; "universal" does not mean effortless.',
  generalRisk: 'The main risk is crowded competition, trust, data access and proving ROI quickly enough for the first buyer to pay.',
  generalAdaptation: 'Use mostly Indian references, local pricing, integrations and implementation support; the underlying workflow and value metric should remain intact.',
  generalExpansion: 'India can be the first beachhead; the same workflow should support UAE, the UK and other markets through connector, language and compliance configuration.',
}), 'utf8');
fs.writeFileSync(path.join(outputDir, 'inspiration_class.md'), report({
  title: 'Inspiration Class: Worth Studying, Not Cloning',
  rows: buckets.inspiration,
  interpretation: 'These are useful problem references, but I would not copy them into India from the description alone. The problem may exist while the buyer, price, workflow, data, distribution or operating model differs. They belong on a discovery radar and need local evidence before becoming a Bayesforce product decision.',
  generalRisk: 'The main risk is that the Indian buyer pays too little, expects heavy customization, or solves the problem through people and informal processes instead of buying a repeatable product.',
  generalAdaptation: 'Re-discover the Mumbai/Pune workflow, local incumbent, budget owner and compliance boundary; expect meaningful product and implementation changes before productizing.',
  generalExpansion: 'A global path is plausible only after choosing a country-specific wedge; India, the UAE and the UK should be treated as separate operating contexts, not one market.',
}), 'utf8');
fs.writeFileSync(path.join(outputDir, 'danger_class.md'), report({
  title: 'Danger Class: High India-First Failure Risk',
  rows: buckets.danger,
  interpretation: 'These ideas may be excellent businesses in their home context, but they are dangerous as an India-first clone. The core proposition appears tied to a foreign institution, regulated system, specialized domain, or local operating network. A global ambition is not enough to make the initial Mumbai/Pune customer economics work.',
  generalRisk: 'The core risk is that the foreign institution, regulation, data, partner network or budget owner does not exist in an equivalent form in India.',
  generalAdaptation: 'An India-specific legal, regulatory, data, partner or operating model would be required, usually with a local domain expert.',
  generalExpansion: 'Global ambition does not rescue the India-first thesis; enter only with a local domain partner, a different initial geography, or a materially different product.',
}), 'utf8');

console.log(`Analyzed ${candidates.length} Bayesforce-surely-fit companies.`);
console.log(`universal=${buckets.universal.length}, inspiration=${buckets.inspiration.length}, danger=${buckets.danger.length}`);
console.log(`Output: ${outputDir}`);
