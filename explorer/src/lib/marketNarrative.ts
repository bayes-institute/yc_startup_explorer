import { Company } from '../types'
import { analyticsFor, groupByLevel, MarketMetric, percent, SegmentLevel } from './market'

type Pattern = {
  label: string
  pattern: RegExp
}

export interface MarketBrief {
  summary: string
  builders: string
  workflow: string
  triedBefore: string
  missing: string
  outcome: string
  caution: string
  themes: string[]
  workflows: string[]
}

export interface NodeBrief {
  line: string
  thesis: string
  caution: string
  themes: string[]
}

const THEME_PATTERNS: Pattern[] = [
  { label: 'AI agents and automation', pattern: /\b(ai|agent|agents|automation|automate|copilot|llm|machine learning|ml)\b/i },
  { label: 'developer infrastructure', pattern: /\b(developer|api|sdk|devtools|infrastructure|cloud|database|github|code|engineering)\b/i },
  { label: 'data and analytics', pattern: /\b(data|analytics|intelligence|insights|warehouse|observability|dashboard|metrics)\b/i },
  { label: 'sales and customer work', pattern: /\b(sales|crm|customer|support|revenue|marketing|gtm|go-to-market|lead)\b/i },
  { label: 'financial operations', pattern: /\b(finance|financial|payments|payroll|billing|invoice|banking|treasury|accounting|tax|expense)\b/i },
  { label: 'healthcare delivery', pattern: /\b(health|healthcare|clinical|patient|doctor|care|medical|clinic|hospital|therapy)\b/i },
  { label: 'compliance, security, and risk', pattern: /\b(compliance|risk|security|fraud|kyc|aml|audit|privacy|identity)\b/i },
  { label: 'marketplaces and commerce', pattern: /\b(marketplace|commerce|ecommerce|retail|merchant|store|shop|consumer|brand)\b/i },
  { label: 'supply chain and logistics', pattern: /\b(logistics|shipping|freight|supply chain|warehouse|delivery|transportation|fleet|inventory)\b/i },
  { label: 'HR and recruiting', pattern: /\b(hr|hiring|recruiting|talent|employee|workforce|benefits|people operations)\b/i },
  { label: 'education and training', pattern: /\b(education|learning|school|student|teacher|training|course|tutor)\b/i },
  { label: 'legal and professional services', pattern: /\b(legal|law|lawyer|contract|professional services|consulting)\b/i },
  { label: 'manufacturing and hardware', pattern: /\b(manufacturing|factory|hardware|robot|robotics|industrial|machine|sensor|iot)\b/i },
  { label: 'climate and energy', pattern: /\b(climate|energy|carbon|electric|solar|battery|grid|sustainability)\b/i },
  { label: 'real estate and construction', pattern: /\b(real estate|construction|property|housing|mortgage|rental|building)\b/i },
  { label: 'biotech and life sciences', pattern: /\b(biotech|biology|drug|genomics|lab|therapeutic|pharma|life sciences)\b/i },
  { label: 'media, creators, and content', pattern: /\b(media|creator|content|video|music|audio|publishing|entertainment)\b/i },
]

const WORKFLOW_PATTERNS: Pattern[] = [
  { label: 'reading documents, forms, and messy records by hand', pattern: /\b(document|docs|pdf|contract|invoice|claim|claims|form|forms|paperwork|record|records)\b/i },
  { label: 'moving work through spreadsheets and back-office tools', pattern: /\b(spreadsheet|excel|workflow|operations|ops|admin|back office|manual)\b/i },
  { label: 'triaging tickets, calls, chats, and inboxes', pattern: /\b(ticket|tickets|support|call|calls|chat|inbox|email|message|messages)\b/i },
  { label: 'searching, researching, and summarizing scattered information', pattern: /\b(search|research|summarize|summary|analysis|analyze|monitor|intelligence|insight)\b/i },
  { label: 'approvals, audits, risk checks, and compliance reviews', pattern: /\b(approval|approvals|audit|risk|compliance|fraud|kyc|aml|security|review)\b/i },
  { label: 'billing, reconciliation, and payment operations', pattern: /\b(payment|payments|billing|invoice|invoices|reconciliation|payroll|expense|accounting)\b/i },
  { label: 'scheduling, dispatching, and coordinating people', pattern: /\b(schedule|scheduling|dispatch|appointment|booking|coordinate|coordination|shift)\b/i },
  { label: 'sourcing, qualifying, and following up with leads or candidates', pattern: /\b(source|sourcing|lead|leads|prospect|recruit|candidate|follow up|outreach)\b/i },
]

const STOP_WORDS = new Set([
  'about', 'across', 'after', 'again', 'against', 'also', 'their', 'there', 'these', 'those', 'through', 'using',
  'users', 'helps', 'build', 'builds', 'building', 'built', 'company', 'companies', 'startup', 'startups',
  'platform', 'software', 'service', 'services', 'solution', 'solutions', 'market', 'markets', 'system', 'systems',
  'product', 'products', 'business', 'businesses', 'teams', 'team', 'customers', 'customer', 'world', 'people',
  'work', 'works', 'working', 'make', 'makes', 'making', 'better', 'based', 'manage', 'management', 'tools',
])

export function buildMarketBrief(
  label: string,
  companies: Company[],
  children: MarketMetric[],
  childKind: string
): MarketBrief {
  const analytics = analyticsFor(companies)
  const themes = topThemes(companies, 4)
  const workflows = topWorkflows(companies, 3)
  const largest = children[0]
  const topThree = children.slice(0, 3)
  const meaningfulFloor = Math.max(3, Math.round(companies.length * 0.015))
  const highestInactive = [...children]
    .filter(child => child.count >= meaningfulFloor)
    .sort((a, b) => b.inactiveRate - a.inactiveRate || b.count - a.count)[0]
  const acquiredLeader = [...children]
    .filter(child => child.count >= meaningfulFloor)
    .sort((a, b) => b.acquired / Math.max(1, b.count) - a.acquired / Math.max(1, a.count))[0]
  const thin = [...children]
    .filter(child => child.count >= 2 && child.count <= Math.max(5, Math.round(companies.length * 0.012)))
    .sort((a, b) => a.count - b.count || a.name.localeCompare(b.name))
    .slice(0, 3)

  const summary = largest
    ? `${label} breaks into ${children.length} visible ${childKind}. ${largest.name} is the largest, with ${largest.count.toLocaleString()} companies and ${percent(largest.share)} of the scope.`
    : `${label} is already at the deepest useful segmentation level. The next split lives in the company cards, descriptions, and customer wedges.`

  const builders = themes.length
    ? `Builders mostly circle ${formatList(themes)}. The repeated question is whether the product owns a specific workflow or only wraps a broad category.`
    : `The descriptions do not collapse into one clean theme. Treat the companies as the source of truth and look for repeated buyers, jobs, and distribution paths.`

  const workflow = workflows.length
    ? `Before software, this work often looked like ${formatList(workflows)}. Strong products here shorten that loop or make the handoff less error-prone.`
    : `The manual workflow is not obvious from the labels alone. Look for who is doing the work today, what tool they live in, and what decision they are trying to make faster.`

  const triedBefore = topThree.length
    ? `The most repeated bets are ${formatList(topThree.map(child => child.name))}. A new founder should assume buyers have seen adjacent pitches and needs a sharper wedge.`
    : `There is not enough child segmentation here to say what has been repeated. Use status, batch, and descriptions to find prior attempts.`

  const missing = thin.length
    ? `Thin branches like ${formatList(thin.map(child => child.name))} have low YC density. That can be whitespace, but it can also mean the market is small, regulated, or hard to reach.`
    : `There is no obvious thin branch at this level. Whitespace is more likely inside a workflow, customer type, or ignored integration than in the top-level map.`

  const outcomeParts = [
    `${percent(analytics.activeRate)} active`,
    `${percent(analytics.inactiveRate)} inactive`,
    `${percent(analytics.acquiredRate)} acquired`,
  ]
  const outcome = `${label} is ${formatList(outcomeParts)}. ${
    highestInactive
      ? `${highestInactive.name} is the clearest inactive pocket at ${percent(highestInactive.inactiveRate)} inactive.`
      : `There is no meaningful child segment large enough to call out as an inactive pocket.`
  } ${
    acquiredLeader && acquiredLeader.acquired > 0
      ? `${acquiredLeader.name} has the strongest acquisition signal in the visible split.`
      : `Acquisition signal is weak or spread out here.`
  }`

  const caution = analytics.concentration === 'Concentrated'
    ? `The map is concentrated. If you enter the largest cluster, the wedge needs to be narrow, painful, and attached to a real budget owner.`
    : analytics.concentration === 'Fragmented'
      ? `The map is fragmented. Category choice matters less than choosing a reachable customer and a workflow that repeats often.`
      : `The map is balanced. There is enough density to learn from peers, but not so much that one cluster explains the whole market.`

  return { summary, builders, workflow, triedBefore, missing, outcome, caution, themes, workflows }
}

export function buildNodeBrief(
  name: string,
  companies: Company[],
  childLevel: SegmentLevel | null,
  parentInactiveRate: number
): NodeBrief {
  const analytics = analyticsFor(companies, childLevel ?? undefined)
  const children = childLevel ? groupByLevel(companies, childLevel) : []
  const themes = topThemes(companies, 3)
  const largest = children[0]
  const acquiredRate = analytics.total ? (analytics.acquired / analytics.total) * 100 : 0
  const themeText = themes.length ? formatList(themes) : 'mixed company descriptions'
  const line = `${companies.length.toLocaleString()} companies, ${percent(analytics.activeRate)} active, mostly around ${themeText}.`
  const thesis = largest
    ? `${name} splits first through ${largest.name}, then into ${children.length - 1} smaller adjacent buckets.`
    : `${name} has little or no deeper segmentation. Compare the company cards to find the real sub-segments.`
  const caution = analytics.inactiveRate > parentInactiveRate + 5
    ? `Inactive rate is above its parent. Read the inactive companies first to find the buyer, timing, or distribution failure.`
    : acquiredRate >= 10
      ? `Acquisition rate is meaningful here. Look for integration value, incumbent demand, or a feature that becomes a larger platform's missing piece.`
      : `Use company histories to test buyer urgency, budget ownership, and whether the workflow happens often enough to support a venture-scale company.`

  return { line, thesis, caution, themes }
}

export function topThemes(companies: Company[], limit = 4): string[] {
  return rankPatterns(companies, THEME_PATTERNS, limit, 2)
}

export function topWorkflows(companies: Company[], limit = 3): string[] {
  return rankPatterns(companies, WORKFLOW_PATTERNS, limit, 2)
}

export function formatList(items: string[]): string {
  const clean = items.filter(Boolean)
  if (clean.length === 0) return ''
  if (clean.length === 1) return clean[0]
  if (clean.length === 2) return `${clean[0]} and ${clean[1]}`
  return `${clean.slice(0, -1).join(', ')}, and ${clean[clean.length - 1]}`
}

function rankPatterns(companies: Company[], patterns: Pattern[], limit: number, fallbackLimit: number): string[] {
  const ranked = patterns
    .map(item => ({
      label: item.label,
      count: companies.reduce((sum, company) => sum + (item.pattern.test(textForCompany(company)) ? 1 : 0), 0),
    }))
    .filter(item => item.count > 0)
    .sort((a, b) => b.count - a.count || a.label.localeCompare(b.label))
    .slice(0, limit)
    .map(item => item.label)

  if (ranked.length >= Math.min(limit, 3)) return ranked

  const fallback = topWords(companies, fallbackLimit)
  return [...ranked, ...fallback.filter(word => !ranked.some(label => label.toLowerCase().includes(word)))].slice(0, limit)
}

function topWords(companies: Company[], limit: number): string[] {
  const counts = new Map<string, number>()
  for (const company of companies) {
    const words = textForCompany(company)
      .toLowerCase()
      .replace(/[^a-z0-9 ]/g, ' ')
      .split(/\s+/)
      .filter(word => word.length > 4 && !STOP_WORDS.has(word))
    for (const word of new Set(words)) {
      counts.set(word, (counts.get(word) ?? 0) + 1)
    }
  }

  return [...counts.entries()]
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .slice(0, limit)
    .map(([word]) => word)
}

function textForCompany(company: Company): string {
  const segment = company.market_industries.segment
  return [
    company.name,
    company.tagline,
    company.description,
    company.market_industries.primary,
    company.market_industries.secondary,
    segment?.l1,
    segment?.l2,
    segment?.l3,
    segment?.adjacent,
    segment?.rationale,
  ].filter(Boolean).join(' ')
}
