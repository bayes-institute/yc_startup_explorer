const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const outputDir = path.join(root, 'outputs', 'global_industry_classification');
const aiListPath = path.join(root, 'data', 'ai_companies_analyzed.txt');

const TAXONOMY = [
  ['AI', 'Companies whose core product is AI models, infrastructure, agents, or AI-native applications. For the known 1,310-company set, AI always takes primary precedence.'],
  ['Software', 'Horizontal or general-purpose software, including developer tools, cloud/SaaS infrastructure, data platforms, cybersecurity, and productivity software.'],
  ['Financial Services', 'Banking, payments, lending, insurance, asset and wealth management, investing, advisory, exchanges, and fintech.'],
  ['Healthcare', 'Care delivery, health services, digital health, biotech, therapeutics, diagnostics, medical devices, and life sciences.'],
  ['Manufacturing', 'Physical production and industrial technology, including food and beverage processing, textiles and apparel production, chemicals and pharmaceuticals manufacturing, electronics and semiconductors, batteries, automotive and transport equipment, aerospace, machinery, construction materials, and consumer goods.'],
  ['Commerce & Marketplaces', 'Retail, wholesale, e-commerce, product marketplaces, merchant infrastructure, and digitally distributed consumer brands.'],
  ['Transportation & Logistics', 'Freight, delivery, mobility, shipping, aviation services, warehousing, fleet operations, and supply-chain services.'],
  ['Hospitality & Travel', 'Restaurants, hotels, food service, travel, tourism, reservations, events, and guest experiences.'],
  ['Education', 'Schools, learning platforms, tutoring, training, assessment, education services, and edtech.'],
  ['Media & Entertainment', 'Media, gaming, music, video, sports entertainment, creator platforms, publishing, and immersive experiences.'],
  ['Real Estate & Construction', 'Property, housing, proptech, architecture, construction, building operations, and home services.'],
  ['Professional Services', 'Consulting and business services, legal, accounting, audit, tax, recruiting, HR, payroll, marketing agencies, and other expert-led services or their vertical technology.'],
  ['Consumer Services', 'Consumer-first social, community, communications, wellness, lifestyle, personal productivity, and household services that are not principally commerce.'],
  ['Agriculture', 'Farming, crops, livestock, aquaculture, agtech, farm inputs, and primary food production.'],
  ['Energy & Climate', 'Energy, utilities, renewables, carbon, climate adaptation, recycling, waste, mining, and environmental technology.'],
  ['Government & Public Sector', 'Government operations, civic technology, public safety, defense missions, elections, and public administration.'],
  ['Telecommunications', 'Telecom carriers, connectivity, wireless networks, and communications infrastructure.'],
  ['Nonprofit & Social Impact', 'Nonprofits, charitable platforms, philanthropy, and mission-first social-impact organizations.'],
];

const TAGS = TAXONOMY.map(([tag]) => tag);

function parseAiSlugs(text) {
  return new Set(text.split(/\r?\n/)
    .filter((line) => line.includes('|') && !/^\s*(#|-)/.test(line))
    .slice(1)
    .map((line) => line.split('|')[0].trim())
    .filter(Boolean));
}

const aiSlugs = parseAiSlugs(fs.readFileSync(aiListPath, 'utf8'));
const EXPLICIT_AI_TAG = /^(Artificial Intelligence|AI|Generative AI|Machine Learning|AI Assistant|AIOps|Deep Learning|Reinforcement Learning|AI-Enhanced Learning|ML|Computer Vision|NLP)$/i;
const STRONG_AI_HEADLINE = /\b(?:AI|AIOps|ML|artificial intelligence|LLMs?|machine learning|generative AI|agentic|foundation(?: \w+)? models?|AI[- ]native|copilot for)\b/i;
const AGENT_HEADLINE = /\bagents?\b/i;
const HUMAN_AGENT_CONTEXT = /\b(?:independent|real estate|estate|insurance|travel) agents?\b/i;

const RULES = {
  'Software': {
    tags: [/^saas$/i, /^developer tools$/i, /^enterprise software$/i, /^cloud computing$/i, /^cybersecurity$/i, /^security$/i, /^api?s?$/i, /^infrastructure$/i, /^open source$/i, /^devops$/i, /^devsecops$/i, /^databases$/i, /^web development$/i, /^cloud workload protection$/i, /^kubernetes$/i, /^graphql$/i, /^networks$/i, /^big data$/i, /^data engineering$/i, /^data science$/i, /^data visualization$/i, /^analytics$/i, /^productivity$/i, /^collaboration$/i, /^documents$/i, /^no-code$/i],
    text: [/\bsoftware\b/i, /\bsaas\b/i, /developer tools?/i, /\bapi\b/i, /cloud platform/i, /cybersecurity/i, /data platform/i, /database/i, /devops/i, /productivity (?:tool|platform|software)/i, /workflow (?:software|platform|automation)/i],
  },
  'Financial Services': {
    tags: [/^fintech$/i, /^finance$/i, /^payments$/i, /^insurance$/i, /^investing$/i, /^investments$/i, /^neobank$/i, /^consumer finance$/i, /^banking as a service$/i, /^lending$/i, /^trading$/i, /^stocks$/i, /^regtech$/i, /^defi$/i, /^cryptocurrency$/i, /^crypto \/ web3$/i, /^remittances$/i, /^microinsurance$/i, /^billing$/i, /^fraud detection$/i, /^fraud prevention$/i, /^cyber insurance$/i, /^conversational banking$/i],
    text: [/\bfintech\b/i, /bank(?:ing|s)?/i, /payments?/i, /venmo/i, /salary advance/i, /lend(?:ing|er)/i, /loans?/i, /credit/i, /insur(?:ance|tech)/i, /underwrit/i, /claims? processing/i, /wealth/i, /asset management/i, /invest(?:ing|ment|or)/i, /capital markets?/i, /trading/i, /brokerage/i, /financial (?:services|advis)/i, /mortgage/i, /crypto/i],
  },
  'Healthcare': {
    tags: [/^healthcare$/i, /^health tech$/i, /^digital health$/i, /^consumer health services$/i, /^biotech$/i, /^biotechnology$/i, /^therapeutics$/i, /^medical devices$/i, /^healthcare it$/i, /^health & wellness$/i, /^mental health tech$/i, /^mental health$/i, /^diagnostics$/i, /^telehealth$/i, /^telemedicine$/i, /^genomics$/i, /^oncology$/i, /^health insurance$/i, /^primary care$/i, /^women's health$/i, /^fertility tech$/i, /^femtech$/i, /^dental$/i, /^pediatrics$/i, /^neurotechnology$/i, /^gene therapy$/i, /^cell therapy$/i, /^drug discovery$/i, /^ai-powered drug discovery$/i, /^synthetic biology$/i, /^medical robotics$/i, /^robotic surgery$/i, /^vaccines$/i, /^drug delivery$/i, /^nanomedicine$/i, /^microfluidics$/i, /^lab-on-a-chip$/i, /^anti-aging$/i, /^sleep tech$/i, /^vr health$/i],
    text: [/health(?:care|tech)?/i, /medical/i, /clinical/i, /patients?/i, /doctors?/i, /physicians?/i, /hospitals?/i, /biotech/i, /biolog(?:y|ical)/i, /therapeutic/i, /\bdrugs?\b/i, /medicines?/i, /drug discover/i, /pharma/i, /diagnos/i, /genom/i, /cancer/i, /mental health/i, /dental/i, /care delivery/i, /caregiv/i, /special needs/i, /food safety/i, /life sciences?/i],
  },
  'Manufacturing': {
    tags: [/^manufacturing$/i, /^hardware$/i, /^hard tech$/i, /^robotics$/i, /^industrial$/i, /^semiconductors$/i, /^electronics$/i, /^automotive$/i, /^aerospace$/i, /^medical devices$/i, /^3d printing$/i, /^advanced materials$/i, /^nanotechnology$/i, /^edge computing semiconductors$/i, /^airplanes$/i, /^satellites$/i, /^rocket(?:ry)?$/i, /^food service robots & machines$/i, /^industrial workplace safety$/i, /^swarm robotics$/i, /^unmanned vehicle$/i, /^smart clothing$/i, /^nanosensors$/i, /^consumer products$/i, /^apparel$/i],
    text: [/manufactur/i, /factory/i, /industrial/i, /hardware/i, /physical product/i, /wearable/i, /drone systems?/i, /robot(?:ics|s)?/i, /semiconductor/i, /\bchips?\b/i, /electronics/i, /battery/i, /automotive/i, /vehicles? (?:manufacturer|equipment)/i, /aerospace/i, /aircraft/i, /satellite/i, /materials? (?:science|production|manufacturer)/i, /chemical/i, /pharmaceutical manufacturing/i, /machinery/i, /production line/i, /consumer goods/i],
  },
  'Commerce & Marketplaces': {
    tags: [/^marketplace$/i, /^e-?commerce$/i, /^retail$/i, /^retail tech$/i, /^grocery$/i, /^fashion$/i, /^apparel$/i, /^consumer products$/i, /^auto commerce$/i, /^cashierless checkout$/i, /^subscriptions$/i, /^crowdfunding$/i, /^art trading platforms$/i, /^sustainable fashion$/i],
    text: [/marketplace/i, /e-?commerce/i, /online (?:store|shopping)/i, /retail/i, /wholesale/i, /merchants?/i, /commerce/i, /shop(?:ping|pers?)/i, /consumer brand/i, /direct-to-consumer/i, /\bdtc\b/i, /buy and sell/i, /sellers?/i],
  },
  'Transportation & Logistics': {
    tags: [/^logistics$/i, /^supply chain$/i, /^delivery$/i, /^transportation$/i, /^warehouse management tech$/i, /^mobility$/i, /^autonomous trucking$/i, /^autonomous delivery$/i, /^digital freight brokerage$/i, /^maritime$/i, /^self-driving vehicles$/i, /^ridesharing$/i, /^navigation$/i, /^air taxis$/i, /^airlines$/i, /^autonomous shipping$/i],
    text: [/logistics/i, /supply chain/i, /freight/i, /shipping/i, /delivery/i, /warehouse/i, /fleet/i, /transportation/i, /mobility/i, /trucking/i, /last[- ]mile/i, /routing/i, /ridesharing/i, /air traffic control/i, /airline/i, /maritime/i, /cargo/i],
  },
  'Hospitality & Travel': {
    tags: [/^travel$/i, /^restaurant tech$/i, /^food & beverage$/i, /^ghost kitchens$/i, /^food$/i, /^booking$/i, /^sustainable tourism$/i],
    text: [/restaurants?/i, /hospitality/i, /hotels?/i, /travel/i, /tourism/i, /reservations?/i, /guest experience/i, /food service/i, /commercial kitchens?/i, /catering/i, /vacation/i],
  },
  'Education': {
    tags: [/^education$/i, /^elearning$/i, /^ai-enhanced learning$/i, /^edtech$/i, /^coding bootcamps$/i, /^kids$/i, /^income share agreements$/i],
    text: [/education/i, /edtech/i, /schools?/i, /students?/i, /teachers?/i, /tutor(?:ing)?/i, /learn(?:ing)? languages?/i, /learning platform/i, /curriculum/i, /classroom/i, /courses?/i, /training platform/i, /assessment/i, /university/i, /college/i],
  },
  'Media & Entertainment': {
    tags: [/^gaming$/i, /^entertainment$/i, /^media$/i, /^video$/i, /^creator economy$/i, /^music$/i, /^podcasts$/i, /^sports tech$/i, /^esports$/i, /^virtual reality$/i, /^augmented reality$/i, /^ar$/i, /^metaverse$/i, /^cloud gaming$/i, /^live$/i, /^culture$/i, /^nft$/i],
    text: [/gaming/i, /games?\b/i, /entertainment/i, /media/i, /creators?/i, /video (?:platform|production|streaming)/i, /music/i, /podcasts?/i, /publishing/i, /ticketing/i, /sports/i, /film/i, /movies?/i, /virtual reality/i, /augmented reality/i, /streaming/i],
  },
  'Real Estate & Construction': {
    tags: [/^proptech$/i, /^real estate$/i, /^construction$/i, /^housing$/i, /^architecture$/i, /^home services$/i, /^furniture$/i, /^smart home assistants$/i, /^home automation$/i, /^smart locks$/i, /^indoor mapping$/i],
    text: [/real estate/i, /property/i, /proptech/i, /construction/i, /contractors?/i, /homeowners?/i, /housing/i, /architecture/i, /architects?/i, /building management/i, /home services/i, /mortgage real estate/i],
  },
  'Professional Services': {
    tags: [/^legaltech$/i, /^legal$/i, /^hr tech$/i, /^recruiting$/i, /^human resources$/i, /^payroll$/i, /^talent acquisition$/i, /^careers$/i, /^market research$/i, /^advertising$/i, /^marketing$/i, /^sales$/i, /^sales enablement$/i, /^crm$/i, /^immigration$/i, /^diversity & inclusion$/i, /^procurement$/i],
    text: [/consult(?:ing|ants?)/i, /professional services/i, /law firms?/i, /legal/i, /lawyers?/i, /accounting/i, /accountants?/i, /bookkeep/i, /audit/i, /tax (?:firm|services|practice)/i, /recruit(?:ing|ers?)/i, /hiring/i, /job seekers?/i, /workforce planning/i, /human resources/i, /\bhr\b/i, /payroll/i, /staffing/i, /talent/i, /market research/i, /marketing agency/i, /sales teams?/i, /business services/i],
  },
  'Consumer Services': {
    tags: [/^consumer$/i, /^community$/i, /^social$/i, /^social media$/i, /^social network$/i, /^messaging$/i, /^dating$/i, /^beauty$/i, /^fitness$/i, /^health & wellness$/i, /^personalization$/i, /^feedback$/i, /^reviews$/i, /^chat$/i, /^smart home assistants$/i, /^gardening$/i, /^skincare$/i, /^note-taking$/i, /^calendar$/i],
    text: [/for consumers/i, /consumer app/i, /social (?:network|platform|app)/i, /community/i, /friends?/i, /dating/i, /messaging/i, /personal (?:assistant|productivity|finance|life)/i, /fitness/i, /wellness/i, /beauty/i, /lifestyle/i, /smartphone repair/i, /households?/i],
  },
  'Agriculture': {
    tags: [/^agriculture$/i, /^sustainable agriculture$/i, /^vertical farming$/i, /^cellular agriculture$/i, /^cultured meat$/i, /^cultivated meat$/i, /^plant-based meat$/i, /^livestock health$/i, /^cannabis$/i, /^3d printed foods$/i, /^clean meat$/i],
    text: [/agricultur/i, /farm(?:ing|ers?|s)?/i, /crops?/i, /livestock/i, /aquaculture/i, /agtech/i, /vertical farm/i, /farm inputs?/i, /food production/i, /cultivated meat/i],
  },
  'Energy & Climate': {
    tags: [/^climate$/i, /^climatetech$/i, /^energy$/i, /^sustainability$/i, /^renewable energy$/i, /^solar power$/i, /^energy storage$/i, /^carbon capture and removal$/i, /^mining$/i, /^hydrogen energy$/i, /^fusion energy$/i, /^small modular reactors$/i, /^alternative battery tech$/i, /^alternative fuels$/i, /^bioplastic$/i, /^smart waste management$/i, /^weather$/i],
    text: [/climate/i, /energy/i, /renewable/i, /solar/i, /carbon/i, /emissions?/i, /sustainab/i, /battery storage/i, /electric grid/i, /utilities?/i, /recycling/i, /waste management/i, /environment/i, /mining/i, /hydrogen/i, /nuclear/i, /weather/i],
  },
  'Government & Public Sector': {
    tags: [/^govtech$/i, /^civic tech$/i, /^election tech$/i, /^defense$/i],
    text: [/government/i, /public sector/i, /govtech/i, /civic/i, /public safety/i, /law enforcement/i, /police/i, /military/i, /defen[sc]e/i, /elections?/i, /public administration/i, /municipal/i],
  },
  'Telecommunications': {
    tags: [/^telecommunications$/i, /^sms$/i, /^speech recognition$/i, /^networks$/i],
    text: [/telecommunications?/i, /telecom/i, /wireless (?:network|carrier|connectivity)/i, /mobile carrier/i, /cellular network/i, /internet service provider/i, /satellite connectivity/i, /broadband/i],
  },
  'Nonprofit & Social Impact': {
    tags: [/^nonprofit$/i],
    text: [/\bnonprofit\b/i, /non-profit/i, /charit(?:y|able)/i, /philanthrop/i, /social impact/i, /donations?/i, /humanitarian/i, /public benefit/i],
  },
};

const DOMAIN_TAGS = TAGS.filter((x) => x !== 'AI' && x !== 'Software');

const MANUAL_PRIMARY = {
  'acunote': 'Software',
  'adthrow': 'Professional Services',
  'apollo-health': 'Healthcare',
  'binary-thumb': 'Software',
  'biocogniv': 'Healthcare',
  'biographicon': 'Healthcare',
  'bitsample': 'Software',
  'boost-biomes': 'Agriculture',
  'braintripping': 'Media & Entertainment',
  'docbot': 'Software',
  'eivod': 'Media & Entertainment',
  'fanhero': 'Media & Entertainment',
  'fithub': 'Consumer Services',
  'fractal-labs': 'Financial Services',
  'hey-healthcare': 'Healthcare',
  'insoshi': 'Consumer Services',
  'job-alchemist': 'Professional Services',
  'laguna': 'Software',
  'lightwell': 'Software',
  'meetyu': 'Consumer Services',
  'mind-emulation-foundation': 'Nonprofit & Social Impact',
  'mixed-media-labs': 'Media & Entertainment',
  'nugget': 'Professional Services',
  'operand': 'Software',
  'parachute': 'Consumer Services',
  'petasales': 'Professional Services',
  'playreader': 'Media & Entertainment',
  'plutis': 'Software',
  'precognate': 'Software',
  'prism-labs': 'Consumer Services',
  'robohr': 'Professional Services',
  'satchel': 'Education',
  'simmery': 'Media & Entertainment',
  'snapboard': 'Consumer Services',
  'spaces-life': 'Real Estate & Construction',
  'stackq': 'Software',
  'talkito': 'Consumer Services',
  'tallyhq': 'Software',
  'therecraft': 'Manufacturing',
  'thinkature': 'Software',
  'volk-wireless': 'Telecommunications',
  'vote-org': 'Nonprofit & Social Impact',
};

function matchesAny(text, patterns) { return patterns.some((pattern) => pattern.test(text)); }

function calculateScores(company) {
  const industries = company.industries || [];
  const headline = `${company.name || ''} ${company.tagline || ''}`;
  const body = `${company.description || ''}`;
  const fallback = company.fallbackText || '';
  const scores = Object.fromEntries(TAGS.filter((x) => x !== 'AI').map((tag) => [tag, 0]));
  const evidence = Object.fromEntries(TAGS.filter((x) => x !== 'AI').map((tag) => [tag, []]));

  for (const [tag, rule] of Object.entries(RULES)) {
    for (const industry of industries) {
      if (matchesAny(industry, rule.tags)) {
        scores[tag] += 12;
        evidence[tag].push(`YC:${industry}`);
      }
    }
    for (const pattern of rule.text) {
      if (pattern.test(headline)) { scores[tag] += 5; evidence[tag].push(`headline:${String(pattern)}`); }
      else if (pattern.test(body)) { scores[tag] += 2; evidence[tag].push(`description:${String(pattern)}`); }
      else if (!headline.trim() && !body.trim() && pattern.test(fallback)) { scores[tag] += 1; evidence[tag].push(`fallback:${String(pattern)}`); }
    }
  }
  return { scores, evidence };
}

function classify(company) {
  const inAiSeed = aiSlugs.has(company.fileSlug) || aiSlugs.has(company.slug);
  const explicitAiMetadata = company.industries.some((industry) => EXPLICIT_AI_TAG.test(industry));
  const headline = `${company.name || ''} ${company.tagline || ''}`;
  const explicitAiHeadline = STRONG_AI_HEADLINE.test(headline) || (AGENT_HEADLINE.test(headline) && !HUMAN_AGENT_CONTEXT.test(headline));
  const knownAi = inAiSeed || explicitAiMetadata || explicitAiHeadline;
  const { scores, evidence } = calculateScores(company);
  // On equal evidence, a substantive vertical outranks generic Software. This
  // makes (for example) non-AI health SaaS Healthcare + Software, not vice versa.
  const rankPriority = (tag) => tag === 'Software' ? TAGS.length : TAGS.indexOf(tag);
  const ranked = Object.entries(scores).sort((a, b) => b[1] - a[1] || rankPriority(a[0]) - rankPriority(b[0]));
  const rankedDomains = ranked.filter(([tag]) => DOMAIN_TAGS.includes(tag));
  let primary;
  let secondary = null;
  let rule = '';

  if (knownAi) {
    primary = 'AI';
    const [domain, domainScore] = rankedDomains[0] || [];
    const hasHeadlineDomainEvidence = domain && evidence[domain].some((item) => item.startsWith('headline:'));
    if (domainScore >= 10 || (domainScore >= 5 && hasHeadlineDomainEvidence)) secondary = domain;
    const basis = inAiSeed
      ? 'Listed in the 1,310-company AI seed'
      : explicitAiMetadata
        ? 'Explicit AI/ML metadata outside the seed'
        : 'Explicit AI-native product language in the company headline';
    rule = secondary ? `${basis}; strongest substantive domain is secondary.` : `${basis}; no substantive vertical domain detected.`;
  } else if (MANUAL_PRIMARY[company.fileSlug]) {
    primary = MANUAL_PRIMARY[company.fileSlug];
    const alt = ranked.find(([tag, score]) => tag !== primary && score >= 12);
    if (alt) secondary = alt[0];
    rule = 'Manual resolution for a company with insufficient structured evidence.';
  } else {
    const [bestTag, bestScore] = ranked[0];
    primary = bestScore > 0 ? bestTag : 'Software';
    const [secondTag, secondScore] = ranked.find(([tag]) => tag !== primary) || [];
    if (secondScore >= 12 && secondScore >= bestScore * 0.45) secondary = secondTag;
    rule = bestScore > 0 ? 'Highest evidence-weighted high-level industry.' : 'Low-evidence fallback to Software for a technology startup.';
  }

  // Avoid tautological or weak secondary tags.
  if (secondary === primary || (primary === 'AI' && secondary === 'Software')) secondary = null;
  const primaryScore = primary === 'AI' ? 100 : (scores[primary] || 0);
  const secondaryScore = secondary ? (scores[secondary] || 0) : 0;
  const nextScore = ranked.find(([tag]) => tag !== primary && tag !== secondary)?.[1] || 0;
  let confidence = 0.55 + Math.min(0.3, primaryScore / 100) + Math.min(0.1, Math.max(0, primaryScore - Math.max(secondaryScore, nextScore)) / 100);
  if (knownAi) confidence = inAiSeed
    ? (secondary ? 0.88 : 0.9)
    : explicitAiMetadata
      ? (secondary ? 0.84 : 0.86)
      : (secondary ? 0.8 : 0.82);
  if (MANUAL_PRIMARY[company.fileSlug]) confidence = 0.62;
  if (ranked[0][1] === 0 && !knownAi && !MANUAL_PRIMARY[company.fileSlug]) confidence = 0.5;
  confidence = Number(Math.min(0.95, confidence).toFixed(2));

  return { primary, secondary, confidence, rule, scores, evidence, knownAi, inAiSeed, explicitAiMetadata, explicitAiHeadline };
}

const files = fs.readdirSync(yamlRoot).filter((name) => name.endsWith('.yaml')).sort();
const assignments = files.map((file) => {
  const raw = fs.readFileSync(path.join(yamlRoot, file), 'utf8');
  const data = yaml.load(raw) || {};
  const fileSlug = file.replace(/\.yaml$/, '');
  const fallbackText = [
    ...(Array.isArray(data.news) ? data.news.map((x) => x?.title || '') : []),
    ...(Array.isArray(data.launches) ? data.launches.map((x) => x?.title || '') : []),
    ...(Array.isArray(data.founders) ? data.founders.map((x) => x?.bio || '') : []),
  ].join(' ');
  const company = {
    file,
    fileSlug,
    slug: data.slug || fileSlug,
    name: data.name || fileSlug,
    status: data.status || 'Unknown',
    tagline: data.tagline || '',
    description: data.description || '',
    industries: Array.isArray(data.industries) ? data.industries.map(String) : [],
    fallbackText,
  };
  return { ...company, ...classify(company) };
});

function counts(key) {
  const map = new Map();
  for (const row of assignments) {
    const value = row[key] || '(none)';
    map.set(value, (map.get(value) || 0) + 1);
  }
  return [...map.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
}

const publicAssignments = assignments.map((row) => ({
  file: row.file,
  slug: row.slug,
  name: row.name,
  status: row.status,
  primary_industry: row.primary,
  secondary_industry: row.secondary,
  confidence: row.confidence,
  classification_rule: row.rule,
  known_ai_company: row.knownAi,
  in_1310_ai_seed: row.inAiSeed,
  explicit_ai_metadata: row.explicitAiMetadata,
  explicit_ai_headline: row.explicitAiHeadline,
  existing_yc_industries: row.industries,
  tagline: row.tagline,
}));

fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(path.join(outputDir, 'industry_taxonomy.json'), JSON.stringify(TAXONOMY.map(([tag, definition]) => ({ tag, definition })), null, 2));
fs.writeFileSync(path.join(outputDir, 'industry_assignments_working.json'), JSON.stringify(assignments, null, 2));
fs.writeFileSync(path.join(outputDir, 'industry_assignments.json'), JSON.stringify(publicAssignments, null, 2));

const report = [
  `Companies classified: ${assignments.length}`,
  `AI primary files: ${assignments.filter((x) => x.knownAi).length}`,
  `In 1,310 AI seed: ${assignments.filter((x) => x.inAiSeed).length}`,
  `Additional AI companies beyond seed: ${assignments.filter((x) => x.knownAi && !x.inAiSeed).length}`,
  `Explicit AI/ML metadata outside seed: ${assignments.filter((x) => x.explicitAiMetadata && !x.inAiSeed).length}`,
  `AI inferred from explicit headline language: ${assignments.filter((x) => x.explicitAiHeadline && !x.inAiSeed && !x.explicitAiMetadata).length}`,
  `With secondary tag: ${assignments.filter((x) => x.secondary).length}`,
  `Low confidence (<0.65): ${assignments.filter((x) => x.confidence < 0.65).length}`,
  '',
  'Primary tags:',
  ...counts('primary').map(([tag, count]) => `${count}\t${tag}`),
  '',
  'Secondary tags:',
  ...counts('secondary').map(([tag, count]) => `${count}\t${tag}`),
  '',
  'AI secondary tags:',
  ...(() => {
    const map = new Map();
    for (const row of assignments.filter((x) => x.knownAi)) map.set(row.secondary || '(none)', (map.get(row.secondary || '(none)') || 0) + 1);
    return [...map.entries()].sort((a, b) => b[1] - a[1]).map(([tag, count]) => `${count}\t${tag}`);
  })(),
  '',
  'Lowest-confidence assignments:',
  ...[...assignments].sort((a, b) => a.confidence - b.confidence || a.file.localeCompare(b.file)).slice(0, 150)
    .map((x) => `${x.confidence.toFixed(2)}\t${x.file}\t${x.primary}${x.secondary ? ` + ${x.secondary}` : ''}\t${x.tagline}`),
].join('\n');
fs.writeFileSync(path.join(outputDir, 'classification_preview.txt'), `${report}\n`);
console.log(report);
