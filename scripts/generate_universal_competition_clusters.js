const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const root = path.resolve(__dirname, '..');
const yamlRoot = path.join(root, 'yc_company_yamls');
const sourceReport = path.join(root, 'outputs', 'geography_fit', 'universal_class.md');
const inspirationReport = path.join(root, 'outputs', 'geography_fit', 'inspiration_class.md');
const outputPath = path.join(root, 'outputs', 'geography_fit', 'universal_competition_clusters.md');

const CLUSTERS = [
  ['outbound', 'AI outbound sales development and personalized outreach', 'These products find or target prospects, generate personalized outbound, run sequences, follow up, and book meetings as an SDR or outbound sales system.'],
  ['intent', 'GTM intent, lead intelligence and ABM prioritization', 'These products identify accounts, people, buying signals, relationships, or fit so revenue teams can prioritize whom to pursue.'],
  ['inbound', 'Website inbound lead capture, qualification and booking', 'These products turn website, phone, form, chat, or advertising inquiries into qualified leads, booked meetings, appointments, or jobs.'],
  ['crm', 'Sales CRM and revenue workflow automation', 'These products maintain CRM truth, automate revenue operations, recommend next actions, and move deal or pipeline work forward.'],
  ['sales_calls', 'Sales call intelligence, coaching and enablement', 'These products listen to, analyze, simulate, or assist sales calls so representatives and managers can improve execution and close more deals.'],
  ['relationships', 'Sales relationship intelligence and introductions', 'These products map professional relationships and business networks to find warm introductions, relevant people, or high-value connections.'],
  ['sales_collateral', 'Sales collateral, proposals, RFPs and deal rooms', 'These products create, manage, or automate the documents, responses, demos, and shared deal materials used to win business.'],
  ['customer_success', 'Customer success, renewals and expansion', 'These products monitor post-sale accounts, identify churn or expansion signals, and automate customer-success actions that retain or grow revenue.'],
  ['implementation', 'B2B software implementation and onboarding automation', 'These products handle the requirements, configuration, administration, and recurring work required to deploy software for a customer.'],
  ['support_agents', 'Customer support ticket resolution and helpdesk agents', 'These products triage, answer, resolve, or automate customer-support tickets across helpdesk, email, chat, and related channels.'],
  ['support_docs', 'Support knowledge bases and customer-facing documentation', 'These products create, update, search, or maintain the knowledge and documentation customers use to understand and adopt a product.'],
  ['cx_intelligence', 'CX conversation analysis and customer intelligence', 'These products turn customer conversations, feedback, and service interactions into themes, reports, quality signals, or decisions for CX and operations teams.'],
  ['user_research', 'AI-moderated user research and interviews', 'These products run surveys, qualitative studies, or AI-led interviews and synthesize responses into research insights.'],
  ['product_analytics', 'Product analytics and user-behavior diagnosis', 'These products observe how users behave in a product and identify engagement, usability, bug, or experience problems.'],
  ['product_discovery', 'Product discovery, feedback synthesis and roadmap prioritization', 'These products consolidate customer feedback and requests, identify product opportunities, and prioritize roadmap work.'],
  ['bi', 'Business intelligence and AI data analysis', 'These products let business users or analysts query, analyze, model, visualize, and report on organizational data.'],
  ['decision_intelligence', 'Decision intelligence and semantic business data models', 'These products define business entities, metrics, rules, relationships, and decision logic so organizations can act consistently on trusted data.'],
  ['reports', 'Automated management reports and strategy deliverables', 'These products generate polished research reports, strategy documents, white papers, or other narrative deliverables from business inputs.'],
  ['meetings', 'Meeting capture, notes and follow-up automation', 'These products capture conversations and turn meetings into notes, actions, reminders, CRM updates, tickets, or searchable organizational memory.'],
  ['presentations', 'Presentation and slide-deck generation', 'These products create, rewrite, format, or maintain professional presentation decks and slides.'],
  ['spreadsheets', 'Spreadsheet, Excel and programmable modeling', 'These products make spreadsheets, Excel workbooks, formulas, financial models, or notebook-like data work programmable and easier to build.'],
  ['documents', 'Document intake, extraction and workflow execution', 'These products collect, review, extract, transform, and synchronize information from documents, forms, PDFs, and related business files.'],
  ['workflow_automation', 'General enterprise workflow and AI-agent automation', 'These products build or deploy broad AI agents and automations that execute multi-step business workflows across existing systems.'],
  ['workflow_discovery', 'Workflow discovery and process redesign', 'These products observe how work is performed, find high-value automation opportunities, map processes, or redesign operations around people and agents.'],
  ['company_brain', 'Company brain and AI workforce orchestration', 'These products provide a shared organizational context or AI workforce that understands company work and takes on broad knowledge-worker or operating tasks.'],
  ['knowledge_search', 'Enterprise knowledge search and contextual answers', 'These products help employees find, navigate, and answer questions from internal company knowledge in the flow of work.'],
  ['work_management', 'Work management, projects and goals', 'These products coordinate projects, tasks, calendars, team communication, workspaces, or organizational goals for human and AI workers.'],
  ['internal_tools', 'Internal tools and custom business applications', 'These products let non-technical teams create custom internal tools, workflows, apps, or software for their own operations.'],
  ['product_management', 'Product management and product development lifecycle', 'These products act as a product manager or coordinate product-development decisions, backlogs, roadmaps, and lifecycle execution.'],
  ['product_adoption', 'Product adoption and in-app guidance', 'These products guide users inside a software product through contextual assistance, walkthroughs, onboarding, and product education.'],
  ['recruiting', 'AI recruiting, sourcing and candidate screening', 'These products source, evaluate, engage, and qualify candidates so employers can move from open role to interview-ready talent.'],
  ['recruiting_ops', 'Recruiting ATS, CRM and executive-search operations', 'These products run the operating system, ATS, CRM, collaboration, and workflow of recruiting or executive-search firms.'],
  ['employee_service', 'Employee service desk and HR operations', 'These products answer employee questions, resolve HR/IT/finance tickets, and automate employee-facing People Ops workflows.'],
  ['workforce_planning', 'Workforce planning, compensation and headcount management', 'These products connect people and finance data to plan headcount, compensation, budgeting, and workforce capacity.'],
  ['culture', 'Workplace wellbeing and organizational culture analytics', 'These products measure, improve, or operationalize employee wellbeing, engagement, culture, and organizational fit.'],
  ['translation', 'Translation and language operations', 'These products translate, localize, or manage multilingual content and language workflows at enterprise scale.'],
  ['cx_training', 'Contact-center training and quality assurance', 'These products train, simulate, evaluate, and improve contact-center representatives and customer-service quality.'],
  ['events', 'Event guest and in-person networking intelligence', 'These products help event organizers and revenue teams capture, understand, match, and develop relationships formed at live events.'],
  ['local_leads', 'Appointment filling and local service lead generation', 'These products help local service professionals fill unused capacity and acquire or book more appointments.'],
];

const OVERRIDES = {
  'aftercare': 'user_research',
  'agentin-ai': 'workflow_automation',
  'aisdr': 'outbound',
  'alai': 'presentations',
  'ambral': 'customer_success',
  'ariglad': 'support_docs',
  'askdata': 'bi',
  'autumn-ai': 'intent',
  'avina': 'intent',
  'backdrop': 'company_brain',
  'basedash': 'bi',
  'berry': 'customer_success',
  'bicycle-ai': 'support_agents',
  'bitboard': 'bi',
  'geo-ai': 'inbound',
  'bluebirds': 'intent',
  'boundo': 'outbound',
  'trycardinal-ai': 'outbound',
  'alphawatch-ai': 'relationships',
  'amorphic-labs': 'sales_collateral',
  'aragorn-ai': 'employee_service',
  'baseframe': 'workflow_discovery',
  'bond': 'company_brain',
  'callback': 'workflow_automation',
  'caretta': 'sales_calls',
  'carousel-technologies': 'spreadsheets',
  'cardinal': 'outbound',
  'centralize': 'relationships',
  'circleback': 'meetings',
  'ciro': 'outbound',
  'clidey': 'decision_intelligence',
  'coLoop': 'cx_intelligence',
  'coloop': 'cx_intelligence',
  'cloud-humans': 'support_agents',
  'coffeeai': 'outbound',
  'cofia': 'workflow_automation',
  'conveo': 'user_research',
  'crmcopilot': 'crm',
  'customeros': 'intent',
  'cuckoo-labs': 'translation',
  'dart': 'work_management',
  'dashworks': 'knowledge_search',
  'dataland': 'support_agents',
  'dataleap': 'company_brain',
  'decisional-ai': 'workflow_automation',
  'demodesk': 'sales_calls',
  'dialect-2': 'sales_collateral',
  'dock': 'company_brain',
  'doe': 'workflow_automation',
  'drymerge': 'crm',
  'duckie': 'support_agents',
  'echo': 'sales_calls',
  'enable-us': 'sales_collateral',
  'fabius': 'sales_calls',
  'fathom': 'meetings',
  'findly': 'bi',
  'fixture': 'crm',
  'flockjay': 'sales_calls',
  'flowscope': 'workflow_discovery',
  'frigade': 'product_adoption',
  'garten': 'culture',
  'gojiberry-ai': 'outbound',
  'golinks': 'knowledge_search',
  'happenstance': 'relationships',
  'hessian': 'workflow_automation',
  'hyper': 'company_brain',
  'hyperbound': 'sales_calls',
  'hyperglue': 'cx_intelligence',
  'inari': 'product_management',
  'infeedo-ai': 'culture',
  'item': 'crm',
  'janet-ai': 'product_management',
  'jestor': 'internal_tools',
  'julius': 'bi',
  'kater-ai': 'bi',
  'kestral': 'product_management',
  'kilvin': 'internal_tools',
  'kular': 'outbound',
  'lantern': 'product_analytics',
  'layup': 'product_adoption',
  'leadbay': 'intent',
  'leena-ai': 'employee_service',
  'lemonlime': 'workflow_automation',
  'letter-ai': 'sales_calls',
  'letterbook': 'support_agents',
  'letterdrop': 'outbound',
  'lightski': 'documents',
  'linkgrep': 'knowledge_search',
  'lopus': 'decision_intelligence',
  'lovage': 'local_leads',
  'lysto': 'crm',
  'melder': 'spreadsheets',
  'mercator': 'bi',
  'meridian-industries': 'bi',
  'meticulate': 'outbound',
  'modus': 'workforce_planning',
  'monterey-ai': 'product_discovery',
  'moots': 'events',
  'motion': 'work_management',
  'namecard-ai': 'relationships',
  'nanocorp': 'company_brain',
  'neptyne': 'spreadsheets',
  'netter': 'decision_intelligence',
  'nex': 'crm',
  'nomi': 'sales_calls',
  'nova': 'crm',
  'octolane-ai': 'crm',
  'omni': 'knowledge_search',
  'openroll': 'workforce_planning',
  'outship': 'recruiting',
  'outset': 'user_research',
  'overstand-labs': 'decision_intelligence',
  'parabolic': 'support_agents',
  'paragon-ai': 'crm',
  'patchwork': 'work_management',
  'penguin-ai': 'inbound',
  'people-ai': 'crm',
  'peppr-ai': 'sales_calls',
  'perfectly': 'recruiting',
  'pigeon': 'documents',
  'pleom': 'bi',
  'pollen': 'customer_success',
  'popl': 'events',
  'poth-labs': 'product_discovery',
  'powerdocs': 'sales_collateral',
  'predictleads': 'intent',
  'primer': 'product_adoption',
  'tryprism': 'recruiting',
  'promptless': 'support_docs',
  'proxis': 'workflow_automation',
  'pylon-2': 'support_agents',
  'quivr': 'support_agents',
  'quotain': 'sales_calls',
  'redbird': 'bi',
  'rocketsdr': 'outbound',
  'routine': 'work_management',
  'savant': 'company_brain',
  'salesgraph': 'crm',
  'scopeai': 'cx_intelligence',
  'silkchart': 'sales_calls',
  'solidroad': 'cx_training',
  'sonnet': 'meetings',
  'sourceress': 'recruiting',
  'speck': 'meetings',
  'spinach-ai': 'meetings',
  'stardex': 'recruiting_ops',
  'stellar': 'work_management',
  'superbar': 'inbound',
  'surface-labs': 'inbound',
  'tableflow': 'documents',
  'talentropy-ai': 'recruiting',
  'thematic': 'cx_intelligence',
  'topo': 'outbound',
  'trellus': 'sales_calls',
  'truva': 'crm',
  'twine': 'inbound',
  'unbabel': 'translation',
  'unhaze': 'intent',
  'unisson': 'implementation',
  'unthread': 'support_agents',
  'usergems': 'intent',
  'userlens': 'customer_success',
  'versive': 'user_research',
  'vizly': 'bi',
  'warmly': 'inbound',
  'watto-ai': 'reports',
  'weave-2': 'relationships',
  'within': 'workflow_discovery',
  'wolfia': 'knowledge_search',
  'workflow86': 'workflow_automation',
  'zeit-ai': 'bi',
  'zuni': 'company_brain',
  'fuse-ai': 'outbound',
  'headstart': 'recruiting',
  'hindsight': 'sales_calls',
  'hyper-4': 'company_brain',
  'tryjanet': 'product_management',
  'lucent': 'product_analytics',
  'opensight': 'support_agents',
  'percept-ai': 'support_agents',
  'pomello': 'culture',
  'roger-2': 'outbound',
  'rollstack-2': 'presentations',
  'salessift': 'intent',
  'saleswhale': 'outbound',
  'scribe': 'outbound',
  'sendbird': 'support_agents',
  'serra': 'recruiting',
  'sidenote': 'meetings',
  'slidely-ai': 'presentations',
};

// These are secondary references only. They are deliberately assigned to one
// existing function when the primary job is close enough to compare directly.
const INSPIRATION_ASSIGNMENTS = {
  'artisan': 'outbound',
  'avoca': 'outbound',
  'champ': 'outbound',
  'firstignite': 'outbound',
  'firstquadrant': 'outbound',
  'flike': 'outbound',
  'floworks': 'outbound',
  'imagine-ai': 'outbound',
  'outrival-inc': 'outbound',
  'persana-ai': 'outbound',
  'popsy': 'outbound',
  'simple-ai': 'outbound',
  'synch': 'outbound',
  'terrakotta': 'outbound',
  'throxy': 'outbound',
  'verbiflow': 'outbound',

  'coldreach': 'intent',
  'leadgenius': 'intent',
  'openmart': 'intent',
  'orange-slice': 'intent',
  'ponyrun': 'intent',
  'terrain': 'intent',

  'cenote': 'inbound',
  'telli': 'inbound',
  'resident-boost': 'inbound',

  'cohesive': 'crm',
  'ergo': 'crm',

  'alguna': 'sales_collateral',
  'inventive-ai': 'sales_collateral',
  'veles': 'sales_collateral',

  'flycode': 'customer_success',
  'slicker': 'customer_success',

  'datafruit': 'implementation',
  'lab0': 'implementation',
  'laminar-com': 'implementation',
  'refactor': 'implementation',
  'redapto': 'implementation',
  'sennu-ai': 'implementation',
  'trope': 'implementation',

  'assembly-com': 'support_agents',
  'boom-ai': 'support_agents',
  'brevy': 'support_agents',
  'calltree': 'support_agents',
  'cignara': 'support_agents',
  'cohere': 'support_agents',
  'fini': 'support_agents',
  'firstsupport-ai': 'support_agents',
  'giga': 'support_agents',
  'hatch': 'support_agents',
  'marr-labs': 'support_agents',
  'minimal-ai': 'support_agents',
  'netomi': 'support_agents',
  'open': 'support_agents',
  'phonely': 'support_agents',
  'roxels': 'support_agents',
  'rulebase': 'support_agents',
  'samora-ai': 'support_agents',
  'typewise': 'support_agents',
  'voiq': 'support_agents',
  'zoltar-labs': 'support_agents',

  'voiceops': 'cx_intelligence',

  'phonic': 'user_research',
  'rallyuxr': 'user_research',
  'unsurvey': 'user_research',

  'kraftful': 'product_discovery',

  'abacum': 'bi',
  'brewit': 'bi',
  'getdot': 'bi',
  'intelligent': 'bi',
  'minusx': 'bi',
  'moby-analytics': 'bi',
  'orbiter': 'bi',
  'patterns': 'bi',
  'payflow-2': 'bi',
  'percival': 'bi',
  'secoda': 'bi',
  'shape': 'bi',
  'turntable': 'bi',
  'upsolve-ai': 'bi',

  'foaster': 'reports',
  'tetra': 'meetings',

  'crunched': 'spreadsheets',
  'dimely': 'spreadsheets',
  'mesh-2': 'spreadsheets',
  'rima-ai': 'spreadsheets',
  'sanifu': 'spreadsheets',

  'docucharm': 'documents',
  'eigenpal': 'documents',
  'invofox': 'documents',
  'panora': 'documents',
  'rowflow': 'documents',

  'abstra': 'workflow_automation',
  'activepieces': 'workflow_automation',
  'getbalance': 'workflow_automation',
  'billow-ai-labs': 'workflow_automation',
  'bizmark': 'workflow_automation',
  'bluebook': 'workflow_automation',
  'campfire-2': 'workflow_automation',
  'cedalio': 'workflow_automation',
  'cifrato': 'workflow_automation',
  'combinely': 'workflow_automation',
  'confido': 'workflow_automation',
  'concourse': 'workflow_automation',
  'cranston-ai': 'workflow_automation',
  'definite': 'workflow_automation',
  'dench-com': 'workflow_automation',
  'elevate-2': 'workflow_automation',
  'expent-inc': 'workflow_automation',
  'fazeshift': 'workflow_automation',
  'finlens': 'workflow_automation',
  'finnt': 'workflow_automation',
  'finto-de': 'workflow_automation',
  'flowglad': 'workflow_automation',
  'forge': 'workflow_automation',
  'fullseam': 'workflow_automation',
  'kestroll': 'workflow_automation',
  'lago': 'workflow_automation',
  'ledgerup': 'workflow_automation',
  'lio': 'workflow_automation',
  'liveflow': 'workflow_automation',
  'loopfour': 'workflow_automation',
  'minerva': 'workflow_automation',
  'mod-ai': 'workflow_automation',
  'modernbanc': 'workflow_automation',
  'peakflo': 'workflow_automation',
  'procindex': 'workflow_automation',
  'rational': 'workflow_automation',
  'rex-inc': 'workflow_automation',
  'pax': 'workflow_automation',
  'speedy-labs': 'workflow_automation',
  'sway-finance': 'workflow_automation',
  'swipe-2': 'workflow_automation',
  'subscriptionflow': 'workflow_automation',
  'taxgpt': 'workflow_automation',
  'tergle': 'workflow_automation',
  'thera': 'workflow_automation',
  'truewind': 'workflow_automation',
  'vendr': 'workflow_automation',
  'zalos': 'workflow_automation',
  'zudowork': 'workflow_automation',

  'almanac': 'company_brain',
  'brainbase-labs': 'company_brain',
  'diana': 'company_brain',
  'glen': 'company_brain',
  'helios': 'company_brain',
  'hyperspell': 'company_brain',
  'iron-leap': 'company_brain',
  'jarmin': 'company_brain',
  'langdock': 'company_brain',
  'lua-global-inc': 'company_brain',
  'nessie': 'company_brain',
  'outlit': 'company_brain',
  'pentagon': 'company_brain',
  'rebolt': 'company_brain',
  'rocketable': 'company_brain',
  'rowboat-labs': 'company_brain',
  'solari-ai': 'company_brain',
  'tamlabs': 'company_brain',
  'tasklet-2': 'company_brain',
  'the-company-company': 'company_brain',
  'theta': 'company_brain',
  'unify': 'company_brain',

  'alpha-research': 'knowledge_search',
  'ardis-ai': 'knowledge_search',
  'artemis-search': 'knowledge_search',
  'cerenovus': 'knowledge_search',
  'epsilon': 'knowledge_search',
  'glimmer': 'knowledge_search',
  'newscatcher': 'knowledge_search',
  'onyx': 'knowledge_search',
  'sota2': 'knowledge_search',
  'trieve': 'knowledge_search',

  'dailybot': 'work_management',
  'freestyle-ai': 'work_management',
  'magic': 'work_management',
  'pre': 'work_management',
  'praxos': 'work_management',
  'scape': 'work_management',
  'sublingual': 'work_management',
  'supafax': 'work_management',
  'taskade': 'work_management',
  'upstream': 'work_management',

  'command-ai': 'product_adoption',

  '10-by-10': 'recruiting',
  'airwork': 'recruiting',
  'alex-com': 'recruiting',
  'arcimus': 'recruiting',
  'asendia-ai': 'recruiting',
  'checkr': 'recruiting',
  'cercli': 'recruiting',
  'fountain': 'recruiting',
  'hirebolt': 'recruiting',
  'landed-2': 'recruiting',
  'lightscreen-ai': 'recruiting',
  'ovlo': 'recruiting',
  'pangea-app': 'recruiting',
  'searchlight': 'recruiting',
  'standout': 'recruiting',
  'superunit': 'recruiting',
  'talentpluto': 'recruiting',
  'vahan': 'recruiting',
  'weekday': 'recruiting',

  'spott': 'recruiting_ops',
  'vela': 'recruiting_ops',

  'varos': 'workflow_discovery',

  'bolto': 'employee_service',
  'humaans': 'employee_service',
  'salarybox': 'employee_service',
  'sira': 'employee_service',
  'warp': 'employee_service',
  'peoplebox': 'workforce_planning',

  'mosaicvoice': 'cx_training',
  'observe-ai': 'cx_training',

  'nowadays': 'events',
  'podium': 'local_leads',
};

function clean(value) {
  return String(value ?? '').replace(/\s+/g, ' ').replace(/[^\x20-\x7E]/g, '').trim();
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

function sourceSlugs() {
  const text = fs.readFileSync(sourceReport, 'utf8');
  const slugs = Array.from(new Set(Array.from(text.matchAll(/\]\(\.\.\/\.\.\/yc_company_yamls\/([^\)]+)\.yaml\)/g), match => match[1])));
  if (slugs.length !== 186) throw new Error(`Expected 186 Universal companies; found ${slugs.length}.`);
  return slugs;
}

function inspirationSlugs() {
  const text = fs.readFileSync(inspirationReport, 'utf8');
  const slugs = Array.from(new Set(Array.from(text.matchAll(/\]\(\.\.\/\.\.\/yc_company_yamls\/([^\)]+)\.yaml\)/g), match => match[1])));
  if (slugs.length !== 254) throw new Error(`Expected 254 Inspiration companies; found ${slugs.length}.`);
  return slugs;
}

function loadCompanies(slugs) {
  return slugs.map(slug => {
    const company = yaml.load(fs.readFileSync(path.join(yamlRoot, `${slug}.yaml`), 'utf8')) || {};
    company.slug = slug;
    return company;
  });
}

const candidates = loadCompanies(sourceSlugs());
const inspirationCandidates = loadCompanies(inspirationSlugs());

const missing = candidates.filter(company => !OVERRIDES[company.slug]);
if (missing.length) {
  throw new Error(`Missing explicit cluster assignments: ${missing.map(company => company.slug).join(', ')}`);
}

const assigned = new Map();
for (const company of candidates) {
  const clusterId = OVERRIDES[company.slug];
  const cluster = CLUSTERS.find(([id]) => id === clusterId);
  if (!cluster) throw new Error(`Unknown cluster ${clusterId} for ${company.slug}.`);
  assigned.set(company.slug, { company, cluster });
}

const grouped = new Map(CLUSTERS.map(cluster => [cluster[0], { cluster, companies: [] }]));
for (const row of assigned.values()) grouped.get(row.cluster[0]).companies.push(row.company);
const activeGroups = [...grouped.values()].filter(group => group.companies.length > 0);
const assignedSlugs = activeGroups.flatMap(group => group.companies.map(company => company.slug));
if (new Set(assignedSlugs).size !== 186 || assignedSlugs.length !== 186) {
  throw new Error('Cluster assignment does not cover 186 unique companies exactly once.');
}

const inspirationSourceSet = new Set(inspirationCandidates.map(company => company.slug));
const invalidInspiration = Object.keys(INSPIRATION_ASSIGNMENTS).filter(slug => !inspirationSourceSet.has(slug));
if (invalidInspiration.length) {
  throw new Error(`Inspiration assignments not found in Inspiration Class: ${invalidInspiration.join(', ')}`);
}

const inspirationAssignmentSlugs = Object.keys(INSPIRATION_ASSIGNMENTS);
if (new Set(inspirationAssignmentSlugs).size !== inspirationAssignmentSlugs.length) {
  throw new Error('Inspiration assignment contains duplicate companies.');
}
const inspirationGrouped = new Map(CLUSTERS.map(cluster => [cluster[0], []]));
for (const company of inspirationCandidates) {
  const clusterId = INSPIRATION_ASSIGNMENTS[company.slug];
  if (!clusterId) continue;
  if (!inspirationGrouped.has(clusterId)) throw new Error(`Unknown inspiration cluster ${clusterId} for ${company.slug}.`);
  inspirationGrouped.get(clusterId).push(company);
}
const matchedInspiration = inspirationCandidates.filter(company => INSPIRATION_ASSIGNMENTS[company.slug]);

function escapeMd(value) {
  return clean(value).replace(/\|/g, '\\|');
}

function companyLinks(companies) {
  return companies
    .sort((a, b) => a.name.localeCompare(b.name))
    .map(company => `[${escapeMd(company.name)}](../../yc_company_yamls/${company.slug}.yaml)`)
    .join('<br>');
}

function companyLinksOrDash(companies) {
  return companies.length ? companyLinks(companies) : '-';
}

activeGroups.sort((a, b) => b.companies.length - a.companies.length || a.cluster[1].localeCompare(b.cluster[1]));
const rows = activeGroups.map(({ cluster, companies }) => [
  `${cluster[1]}<br>${cluster[2]}`,
  companies.length,
  companyLinks(companies),
  companyLinksOrDash(inspirationGrouped.get(cluster[0])),
]);

const lines = [
  '# Universal Class Competition Clusters',
  '',
  'Primary source: `outputs/geography_fit/universal_class.md`.',
  'Secondary source: `outputs/geography_fit/inspiration_class.md`.',
  '',
  `Companies clustered: ${assignedSlugs.length}`,
  `Eventual functions: ${activeGroups.length}`,
  `Additional Inspiration matches: ${matchedInspiration.length} of ${inspirationCandidates.length}`,
  '',
  '## Clustering Rule',
  '',
  'A company is placed with another company when a buyer could reasonably use either product or service to perform the same primary job. Small differences in model, interface, integrations, or positioning are deliberately ignored. Adjacent tools remain separate when one is mainly an input, layer, channel, or downstream consumer of the other.',
  '',
  'Every Universal company appears exactly once. Additional Inspiration contains only Inspiration Class companies whose primary job is close enough to study alongside the function; they are secondary references, not additions to the Universal Class count. The list is based on the raw YAML tagline, description, industries, and market rationale; the YC AI segment is used as a supporting signal, not as the clustering rule.',
  '',
  '## Function Clusters',
  '',
  '| Function | Company Count | List of Companies | Additional Inspiration |',
  '|---|---:|---|---|',
  ...rows.map(row => `| ${row.map(value => typeof value === 'number' ? value : value).join(' | ')} |`),
  '',
];

fs.writeFileSync(outputPath, lines.join('\n'), 'utf8');
console.log(`Clustered ${assignedSlugs.length} companies into ${activeGroups.length} functions.`);
console.log(`Output: ${outputPath}`);
