import { Company, MarketScope } from '../types'
import { analyticsFor, companyMatchesScope, groupByLevel, MarketMetric, percent, scopeLabel, scopePath, SegmentLevel } from '../lib/market'
import { buildMarketBrief, formatList, topThemes, topWorkflows } from '../lib/marketNarrative'
import { MARKET_CARTOGRAPHY } from '../data/marketCartography'

interface Props {
  companies: Company[]
  scope: MarketScope
  onBrowseCompanies: () => void
}

function nextLevelFor(scope: MarketScope): SegmentLevel | undefined {
  if (scope.l3) return undefined
  if (scope.l2) return 'l3'
  if (scope.l1) return 'l2'
  if (scope.industry) return 'l1'
  return 'industry'
}

function levelLabel(level: SegmentLevel | undefined) {
  if (level === 'industry') return 'industries'
  if (level === 'l1') return 'L1 markets'
  if (level === 'l2') return 'L2 workflows'
  if (level === 'l3') return 'L3 clusters'
  return 'companies'
}

function statusRate(metric: MarketMetric, status: 'acquired' | 'inactive') {
  if (!metric.count) return 0
  return status === 'acquired' ? (metric.acquired / metric.count) * 100 : metric.inactiveRate
}

function Stat({ label, value, note }: { label: string; value: string; note: string }) {
  return (
    <div className="rounded-lg border border-slate-200 bg-white px-4 py-3">
      <p className="text-[10px] font-semibold uppercase tracking-[0.12em] text-slate-400">{label}</p>
      <p className="mt-1 text-xl font-semibold tracking-tight text-slate-900">{value}</p>
      <p className="mt-0.5 text-[11px] text-slate-500">{note}</p>
    </div>
  )
}

function SignalList({ title, items, emptyText }: { title: string; items: string[]; emptyText?: string }) {
  return (
    <div>
      <p className="text-[10px] font-semibold uppercase tracking-[0.12em] text-slate-400">{title}</p>
      {items.length ? (
        <div className="mt-2 space-y-2">
          {items.map(item => <SignalRow key={item} text={item} />)}
        </div>
      ) : emptyText ? (
        <p className="mt-2 text-xs leading-5 text-slate-500">{emptyText}</p>
      ) : null}
    </div>
  )
}

function SignalRow({ text }: { text: string }) {
  const [head, ...tail] = text.split(',')
  const path = head.split('>').map(part => part.trim()).filter(Boolean)
  const note = tail.join(',').trim()

  return (
    <div className="rounded-lg border border-slate-100 bg-slate-50 px-3 py-2.5">
      <div className="flex flex-wrap items-center gap-1.5">
        {path.map((part, index) => (
          <span key={`${part}-${index}`} className="inline-flex items-center gap-1.5">
            {index > 0 && <span className="text-slate-300">/</span>}
            <span className={index === path.length - 1 ? 'text-xs font-semibold text-slate-800' : 'text-xs text-slate-500'}>{part}</span>
          </span>
        ))}
      </div>
      {note && <p className="mt-1.5 text-[11px] leading-4 text-slate-500">{note}</p>}
    </div>
  )
}

function SplitTable({ children, level }: { children: MarketMetric[]; level: SegmentLevel | undefined }) {
  const max = children[0]?.count ?? 1
  return (
    <div className="overflow-hidden rounded-lg border border-slate-200 bg-white">
      <div className="flex items-center justify-between gap-4 border-b border-slate-200 px-4 py-3">
        <div>
          <p className="text-sm font-semibold text-slate-900">Current split</p>
          <p className="mt-0.5 text-[11px] text-slate-500">{level ? `Showing ${levelLabel(level)} inside the selected scope.` : 'This branch has no deeper segmentation.'}</p>
        </div>
        {children.length > 0 && <span className="text-[10px] font-semibold uppercase tracking-[0.12em] text-slate-400">{children.length} buckets</span>}
      </div>
      {children.length === 0 ? (
        <p className="px-4 py-5 text-xs leading-5 text-slate-500">Use the company list to inspect the narrower wedges in this deepest branch.</p>
      ) : (
        <div className="divide-y divide-slate-100">
          {children.slice(0, 12).map(child => (
            <div key={child.name} className="grid gap-3 px-4 py-3 text-xs text-slate-600 lg:grid-cols-[minmax(220px,1fr)_120px_90px_90px_90px] lg:items-center">
              <div className="min-w-0">
                <div className="flex items-center justify-between gap-3 lg:block">
                  <p className="truncate font-medium text-slate-850">{child.name}</p>
                  <span className="shrink-0 tabular-nums text-slate-500 lg:hidden">{child.count}</span>
                </div>
                <div className="mt-2 h-1.5 overflow-hidden rounded-full bg-slate-100">
                  <div className="h-full rounded-full bg-orange-400" style={{ width: `${Math.max(2, (child.count / max) * 100)}%` }} />
                </div>
              </div>
              <div className="hidden text-right tabular-nums lg:block">{child.count.toLocaleString()} companies</div>
              <div className="hidden text-right tabular-nums lg:block">{percent(child.share)}</div>
              <div className="hidden text-right tabular-nums text-emerald-700 lg:block">{percent(child.activeRate)} active</div>
              <div className="hidden text-right tabular-nums lg:block">{percent(child.inactiveRate)} inactive</div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default function MarketOverview({ companies, scope, onBrowseCompanies }: Props) {
  const scopedCompanies = companies.filter(company => companyMatchesScope(company, scope))
  const nextLevel = nextLevelFor(scope)
  const children = nextLevel ? groupByLevel(scopedCompanies, nextLevel) : []
  const analytics = analyticsFor(scopedCompanies, nextLevel)
  const cartography = scope.industry ? MARKET_CARTOGRAPHY[scope.industry] : null
  const l1Definition = scope.l1 ? cartography?.l1.find(node => node.name === scope.l1)?.definition : null
  const brief = buildMarketBrief(scopeLabel(scope), scopedCompanies, children, levelLabel(nextLevel))
  const themes = topThemes(scopedCompanies, 5)
  const workflows = topWorkflows(scopedCompanies, 3)
  const crowdedSignals = scope.industry && !scope.l1 && cartography?.crowdedAreas.length
    ? cartography.crowdedAreas
    : children.slice(0, 3).map(child => `${child.name}, ${child.count.toLocaleString()} companies and ${percent(child.share)} of this split`)
  const sparseSignals = scope.industry && !scope.l1 && cartography?.whiteSpaces.length
    ? cartography.whiteSpaces
    : children
      .filter(child => child.count >= 2 && child.count <= Math.max(5, Math.round(scopedCompanies.length * 0.015)))
      .slice(0, 3)
      .map(child => `${child.name}, low YC density at ${child.count.toLocaleString()} companies`)
  const inactivePockets = children
    .filter(child => child.count >= 3 && child.inactiveRate > analytics.inactiveRate + 5)
    .sort((a, b) => statusRate(b, 'inactive') - statusRate(a, 'inactive'))
    .slice(0, 3)
  const acquisitionPockets = children
    .filter(child => child.count >= 3 && child.acquired > 0)
    .sort((a, b) => statusRate(b, 'acquired') - statusRate(a, 'acquired'))
    .slice(0, 3)
  const exampleCompanies = [
    ...scopedCompanies.filter(company => company.status === 'Acquired').slice(0, 2),
    ...scopedCompanies.filter(company => company.status === 'Inactive').slice(0, 2),
    ...scopedCompanies.filter(company => company.status === 'Active').slice(0, 3),
  ].filter((company, index, list) => list.findIndex(item => item.slug === company.slug) === index).slice(0, 5)

  return (
    <div className="mx-auto w-full max-w-[1500px] px-5 py-6 lg:px-8 lg:py-8">
      <section className="flex flex-col gap-5 border-b border-slate-200 pb-6 lg:flex-row lg:items-end lg:justify-between">
        <div className="max-w-3xl">
          <p className="text-[11px] font-semibold uppercase tracking-[0.16em] text-orange-600">Landscape</p>
          <h1 className="mt-2 text-2xl font-semibold tracking-tight text-slate-950 sm:text-3xl">{scopeLabel(scope)}</h1>
          <p className="mt-2 text-sm leading-6 text-slate-600">
            {scopePath(scope).length === 0
              ? 'Use the navbar filters to move from industry to L1, L2, and L3. This page updates the market readout at each level.'
              : cartography?.primaryAxis || brief.summary}
          </p>
        </div>
        <button onClick={onBrowseCompanies} className="self-start rounded-lg bg-slate-900 px-3.5 py-2 text-xs font-semibold text-white hover:bg-slate-800 lg:self-auto">
          Browse {scopedCompanies.length.toLocaleString()} companies
        </button>
      </section>

      <section className="mt-5 grid grid-cols-2 gap-2.5 lg:grid-cols-4">
        <Stat label="Companies" value={analytics.total.toLocaleString()} note={scopePath(scope).join(' / ') || 'Full directory'} />
        <Stat label="Active" value={percent(analytics.activeRate)} note={`${analytics.active.toLocaleString()} companies`} />
        <Stat label="Inactive" value={percent(analytics.inactiveRate)} note={`${analytics.inactive.toLocaleString()} companies`} />
        <Stat label="Acquired" value={percent(analytics.acquiredRate)} note={`${analytics.acquired.toLocaleString()} companies`} />
      </section>

      <section className="mt-5 grid gap-4 xl:grid-cols-[minmax(0,1fr)_minmax(360px,0.72fr)]">
        <div className="rounded-lg border border-slate-200 bg-white p-5">
          <p className="text-[10px] font-semibold uppercase tracking-[0.14em] text-slate-400">Market frame</p>
          <p className="mt-2 text-sm leading-6 text-slate-700">{l1Definition || cartography?.synthesis || brief.summary}</p>
          <div className="mt-5 grid gap-4 md:grid-cols-2">
            {themes.length > 0 && (
              <div className="border-t border-slate-100 pt-3">
                <p className="text-[10px] font-semibold uppercase tracking-[0.12em] text-slate-400">Repeated themes</p>
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {themes.map(theme => <span key={theme} className="rounded-full border border-slate-200 bg-slate-50 px-2 py-1 text-[11px] font-medium text-slate-600">{theme}</span>)}
                </div>
              </div>
            )}
            {workflows.length > 0 && (
              <div className="border-t border-slate-100 pt-3">
                <p className="text-[10px] font-semibold uppercase tracking-[0.12em] text-slate-400">Manual work being replaced</p>
                <p className="mt-1.5 text-xs leading-5 text-slate-600">{formatList(workflows)}.</p>
              </div>
            )}
          </div>
        </div>

        <div className="rounded-lg border border-orange-100 bg-[#fffaf5] p-5">
          <p className="text-[10px] font-semibold uppercase tracking-[0.14em] text-orange-600">Where to look harder</p>
          <div className="mt-4 space-y-5">
            <SignalList title="Crowded bets" items={crowdedSignals} />
            <SignalList title="Sparse bets" items={sparseSignals} emptyText="No sparse child bucket is visible at this level." />
          </div>
        </div>
      </section>

      <section className="mt-5 grid gap-4 xl:grid-cols-[minmax(0,1.2fr)_minmax(360px,0.62fr)]">
        <SplitTable children={children} level={nextLevel} />

        <div className="rounded-lg border border-slate-200 bg-white p-5">
          <p className="text-sm font-semibold text-slate-900">Outcome pockets</p>
          <div className="mt-4 space-y-4">
            {inactivePockets.length > 0 && (
              <SignalList
                title="Higher inactive rate"
                items={inactivePockets.map(child => `${child.name}, ${percent(child.inactiveRate)} inactive across ${child.count.toLocaleString()} companies`)}
              />
            )}
            {acquisitionPockets.length > 0 && (
              <SignalList
                title="Acquisition signal"
                items={acquisitionPockets.map(child => `${child.name}, ${child.acquired.toLocaleString()} acquired out of ${child.count.toLocaleString()} companies`)}
              />
            )}
            {inactivePockets.length === 0 && acquisitionPockets.length === 0 && (
              <p className="text-xs leading-5 text-slate-500">No child bucket has a strong enough outcome signal at this level. Narrow the scope or inspect company histories.</p>
            )}
          </div>
        </div>
      </section>

      {exampleCompanies.length > 0 && (
        <section className="mt-5 rounded-lg border border-slate-200 bg-white p-5">
          <div className="flex items-center justify-between gap-4">
            <div>
              <p className="text-sm font-semibold text-slate-900">Company histories to inspect</p>
              <p className="mt-1 text-[11px] text-slate-500">A quick mix of acquired, inactive, and active companies in the current scope.</p>
            </div>
            <button onClick={onBrowseCompanies} className="text-xs font-semibold text-orange-600 hover:text-orange-700">Open cards</button>
          </div>
          <div className="mt-4 grid gap-2 md:grid-cols-2 xl:grid-cols-5">
            {exampleCompanies.map(company => (
              <div key={company.slug} className="rounded-lg border border-slate-100 bg-slate-50 px-3 py-3">
                <div className="flex items-center justify-between gap-2">
                  <p className="truncate text-xs font-semibold text-slate-900">{company.name}</p>
                  {company.status && <span className="shrink-0 text-[10px] text-slate-500">{company.status}</span>}
                </div>
                <p className="mt-1 line-clamp-2 text-[11px] leading-4 text-slate-500">{company.tagline || company.description || 'No description available'}</p>
              </div>
            ))}
          </div>
        </section>
      )}
    </div>
  )
}
