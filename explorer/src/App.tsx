import { useCallback, useEffect, useMemo, useState } from 'react'
import Fuse from 'fuse.js'
import { ActiveFilters, Company, MarketScope } from './types'
import CompanyCard from './components/CompanyCard'
import CompanyDetail from './components/CompanyDetail'
import ComparePanel from './components/ComparePanel'
import FilterSidebar from './components/FilterSidebar'
import FounderFitDetail from './components/FounderFitDetail'
import MarketOverview from './components/MarketOverview'
import { founderFitScore, founderFitVerdict } from './lib/founderFit'
import { analyticsFor, companyMatchesScope, groupByLevel, percent, scopeLabel, scopePath } from './lib/market'

type WorkspaceView = 'landscape' | 'companies' | 'saved'
type SortMode = 'relevance' | 'newest' | 'crowding' | 'name' | 'team' | 'founderFit' | 'founderRisk'

const PAGE_SIZE = 36
const EMPTY_SCOPE: MarketScope = { industry: null, l1: null, l2: null, l3: null }

const emptyFilters = (): ActiveFilters => ({
  batches: new Set(),
  statuses: new Set(),
  countries: new Set(),
  teamSize: null,
  founderFit: new Set(),
})

function matchesTeamSize(size: number | null, bucket: string | null): boolean {
  if (!bucket) return true
  if (size === null) return false
  if (bucket === 'tiny') return size <= 10
  if (bucket === 'small') return size >= 11 && size <= 50
  if (bucket === 'mid') return size >= 51 && size <= 200
  if (bucket === 'large') return size > 200
  return true
}

function batchScore(batch: string | null): number {
  if (!batch) return 0
  return parseInt(batch.slice(1), 10) * 2 + (batch[0] === 'S' ? 1 : 0)
}

function readSaved(): string[] {
  try {
    const value = JSON.parse(localStorage.getItem('yc-saved') || '[]')
    return Array.isArray(value) ? value : []
  } catch {
    return []
  }
}

export default function App() {
  const [companies, setCompanies] = useState<Company[]>([])
  const [loading, setLoading] = useState(true)
  const [view, setView] = useState<WorkspaceView>('landscape')
  const [scope, setScope] = useState<MarketScope>(EMPTY_SCOPE)
  const [query, setQuery] = useState('')
  const [filters, setFilters] = useState<ActiveFilters>(emptyFilters)
  const [sortMode, setSortMode] = useState<SortMode>('newest')
  const [page, setPage] = useState(1)
  const [selectedSlug, setSelectedSlug] = useState<string | null>(null)
  const [fitSlug, setFitSlug] = useState<string | null>(null)
  const [filterOpen, setFilterOpen] = useState(false)
  const [saved, setSaved] = useState<string[]>(readSaved)
  const [compare, setCompare] = useState<string[]>([])
  const [compareOpen, setCompareOpen] = useState(false)

  useEffect(() => {
    fetch('/companies.json')
      .then(response => response.json())
      .then((data: Company[]) => setCompanies(data))
      .catch(error => console.error('Failed to load companies.json', error))
      .finally(() => setLoading(false))
  }, [])

  const fuse = useMemo(() => new Fuse(companies, {
    keys: [
      { name: 'name', weight: 4 },
      { name: 'tagline', weight: 2.5 },
      { name: 'market_industries.primary', weight: 2 },
      { name: 'market_industries.segment.l1', weight: 1.8 },
      { name: 'market_industries.segment.l2', weight: 1.8 },
      { name: 'market_industries.segment.l3', weight: 1.8 },
      { name: 'description', weight: 0.6 },
      { name: 'city', weight: 0.4 },
    ],
    threshold: 0.34,
    ignoreLocation: true,
    minMatchCharLength: 2,
  }), [companies])

  const industries = useMemo(() => groupByLevel(companies, 'industry'), [companies])
  const marketScopedCompanies = useMemo(() => companies.filter(company => companyMatchesScope(company, scope)), [companies, scope])
  const marketAnalytics = useMemo(() => analyticsFor(marketScopedCompanies), [marketScopedCompanies])
  const segmentOptions = useMemo(() => {
    const industryBase = scope.industry
      ? companies.filter(company => company.market_industries.primary === scope.industry)
      : companies
    const l1 = groupByLevel(industryBase, 'l1')
    const l1Base = scope.l1
      ? industryBase.filter(company => company.market_industries.segment?.l1 === scope.l1)
      : []
    const l2 = scope.l1 ? groupByLevel(l1Base, 'l2') : []
    const l2Base = scope.l2
      ? l1Base.filter(company => company.market_industries.segment?.l2 === scope.l2)
      : []
    const l3 = scope.l2 ? groupByLevel(l2Base, 'l3') : []
    return { l1, l2, l3 }
  }, [companies, scope.industry, scope.l1, scope.l2])

  const clusterCounts = useMemo(() => {
    const counts = new Map<string, number>()
    for (const company of companies) {
      const segment = company.market_industries.segment
      const key = segment?.l3 || segment?.l2 || segment?.l1 || 'Unclassified'
      counts.set(key, (counts.get(key) ?? 0) + 1)
    }
    return counts
  }, [companies])

  const filtered = useMemo(() => {
    let result = query.trim().length >= 2 ? fuse.search(query.trim()).map(item => item.item) : [...companies]
    result = result.filter(company => companyMatchesScope(company, scope))
    if (view === 'saved') result = result.filter(company => saved.includes(company.slug))
    if (filters.batches.size) result = result.filter(company => company.batch && filters.batches.has(company.batch))
    if (filters.statuses.size) result = result.filter(company => company.status && filters.statuses.has(company.status))
    if (filters.countries.size) result = result.filter(company => company.country && filters.countries.has(company.country))
    if (filters.teamSize) result = result.filter(company => matchesTeamSize(company.team_size, filters.teamSize))
    if (filters.founderFit.size) result = result.filter(company => filters.founderFit.has(founderFitVerdict(company)))

    if (!(query.trim().length >= 2 && sortMode === 'relevance')) {
      result.sort((a, b) => {
        if (sortMode === 'name') return a.name.localeCompare(b.name)
        if (sortMode === 'team') return (b.team_size ?? -1) - (a.team_size ?? -1)
        if (sortMode === 'founderFit') return founderFitScore(b) - founderFitScore(a) || a.name.localeCompare(b.name)
        if (sortMode === 'founderRisk') {
          const aScore = founderFitScore(a)
          const bScore = founderFitScore(b)
          return (aScore < 0 ? 101 : aScore) - (bScore < 0 ? 101 : bScore) || a.name.localeCompare(b.name)
        }
        if (sortMode === 'crowding') {
          const aKey = a.market_industries.segment?.l3 || a.market_industries.segment?.l2 || a.market_industries.segment?.l1 || 'Unclassified'
          const bKey = b.market_industries.segment?.l3 || b.market_industries.segment?.l2 || b.market_industries.segment?.l1 || 'Unclassified'
          return (clusterCounts.get(bKey) ?? 0) - (clusterCounts.get(aKey) ?? 0)
        }
        return batchScore(b.batch) - batchScore(a.batch) || a.name.localeCompare(b.name)
      })
    }
    return result
  }, [clusterCounts, companies, filters, fuse, query, saved, scope, sortMode, view])

  const visible = filtered.slice(0, page * PAGE_SIZE)
  const selectedCompany = selectedSlug ? companies.find(company => company.slug === selectedSlug) ?? null : null
  const fitCompany = fitSlug ? companies.find(company => company.slug === fitSlug) ?? null : null
  const compareCompanies = compare.map(slug => companies.find(company => company.slug === slug)).filter((company): company is Company => Boolean(company))
  const activeFilterCount = filters.batches.size + filters.statuses.size + filters.countries.size + filters.founderFit.size + (filters.teamSize ? 1 : 0)

  const setIndustry = (industry: string | null) => {
    setScope({ industry, l1: null, l2: null, l3: null })
    setPage(1)
  }

  const setL1 = (l1: string | null) => {
    setScope(current => ({ ...current, l1, l2: null, l3: null }))
    setPage(1)
  }

  const setL2 = (l2: string | null) => {
    setScope(current => ({ ...current, l2, l3: null }))
    setPage(1)
  }

  const setL3 = (l3: string | null) => {
    setScope(current => ({ ...current, l3 }))
    setPage(1)
  }

  const changeView = (next: WorkspaceView) => {
    setView(next)
    setPage(1)
  }

  const handleSearch = (value: string) => {
    setQuery(value)
    setPage(1)
    if (value.trim()) setView('companies')
  }

  const handleFilterChange = useCallback(<K extends keyof ActiveFilters>(key: K, value: ActiveFilters[K]) => {
    setFilters(current => ({ ...current, [key]: value }))
    setPage(1)
  }, [])

  const toggleSaved = (slug: string) => {
    setSaved(current => {
      const next = current.includes(slug) ? current.filter(item => item !== slug) : [...current, slug]
      localStorage.setItem('yc-saved', JSON.stringify(next))
      return next
    })
  }

  const toggleCompare = (slug: string) => {
    setCompare(current => current.includes(slug) ? current.filter(item => item !== slug) : current.length < 4 ? [...current, slug] : current)
  }

  const openCompany = (slug: string) => setSelectedSlug(slug)

  const exportSaved = () => {
    const rows = companies.filter(company => saved.includes(company.slug))
    const header = ['Company', 'Tagline', 'Status', 'Batch', 'Industry', 'L1', 'L2', 'L3', 'Founder fit', 'Fit score', 'Website']
    const escape = (value: string | number | null | undefined) => `"${String(value ?? '').replace(/"/g, '""')}"`
    const csv = [header, ...rows.map(company => [company.name, company.tagline, company.status, company.batch, company.market_industries.primary, company.market_industries.segment?.l1, company.market_industries.segment?.l2, company.market_industries.segment?.l3, founderFitVerdict(company), company.founder_fit?.fit_score, company.website])]
      .map(row => row.map(escape).join(','))
      .join('\n')
    const url = URL.createObjectURL(new Blob([csv], { type: 'text/csv' }))
    const link = document.createElement('a')
    link.href = url
    link.download = 'yc-explorer-saved.csv'
    link.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="flex h-screen flex-col overflow-hidden bg-[#f7f7f5] font-sans text-slate-900">
      <header className="z-30 shrink-0 border-b border-slate-200 bg-white">
        <div className="flex h-16 items-center gap-3 px-4 lg:px-6">
          <button onClick={() => changeView('landscape')} className="flex shrink-0 items-center gap-2.5">
            <span className="flex h-7 w-7 items-center justify-center rounded-md bg-orange-500 text-sm font-bold text-white">Y</span>
            <span className="hidden text-sm font-semibold tracking-tight text-slate-900 sm:block">YC Explorer</span>
          </button>

          <div className="relative mx-auto w-full max-w-2xl">
            <svg className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="11" cy="11" r="7" strokeWidth="2" /><path d="M20 20l-4-4" strokeWidth="2" strokeLinecap="round" /></svg>
            <input value={query} onChange={event => handleSearch(event.target.value)} placeholder="Search 6,135 companies, markets, or ideas" className="w-full rounded-xl border border-slate-200 bg-slate-50 py-2.5 pl-9 pr-9 text-sm text-slate-900 outline-none transition focus:border-orange-300 focus:bg-white focus:ring-2 focus:ring-orange-100" />
            {query && <button onClick={() => handleSearch('')} className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-700" aria-label="Clear search">×</button>}
          </div>

          <button onClick={() => changeView('saved')} className="hidden shrink-0 items-center gap-1.5 rounded-lg px-2.5 py-2 text-xs font-medium text-slate-500 hover:bg-slate-50 hover:text-slate-800 sm:flex">
            <svg className="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M6 4.75A1.75 1.75 0 017.75 3h8.5A1.75 1.75 0 0118 4.75V21l-6-3.5L6 21V4.75z" strokeWidth="1.7" strokeLinejoin="round" /></svg>
            {saved.length}
          </button>
          <button onClick={() => compare.length && setCompareOpen(true)} className={`hidden shrink-0 items-center gap-1.5 rounded-lg px-2.5 py-2 text-xs font-medium sm:flex ${compare.length ? 'bg-slate-900 text-white' : 'text-slate-300'}`}>
            Compare {compare.length || ''}
          </button>
        </div>

        <div className="flex min-h-12 items-center gap-3 overflow-x-auto border-t border-slate-100 px-4 py-2 lg:px-6">
          <nav className="flex shrink-0 rounded-lg bg-slate-100 p-0.5">
            {([['landscape', 'Landscape'], ['companies', 'Companies'], ['saved', `Saved ${saved.length}`]] as [WorkspaceView, string][]).map(([key, label]) => (
              <button key={key} onClick={() => changeView(key)} className={`rounded-md px-3 py-1.5 text-xs font-medium transition ${view === key ? 'bg-white text-slate-900 shadow-sm' : 'text-slate-500 hover:text-slate-800'}`}>{label}</button>
            ))}
          </nav>

          <div className="h-5 w-px shrink-0 bg-slate-200" />

          <label className="flex shrink-0 items-center gap-2 text-[11px] text-slate-400">
            Industry
            <select value={scope.industry ?? ''} onChange={event => setIndustry(event.target.value || null)} className="max-w-56 rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-medium text-slate-700 outline-none focus:border-orange-300">
              <option value="">All industries</option>
              {industries.map(industry => <option key={industry.name} value={industry.name}>{industry.name} ({industry.count})</option>)}
            </select>
          </label>

          {segmentOptions.l1.length > 0 && (
            <label className="flex shrink-0 items-center gap-2 text-[11px] text-slate-400">
              L1
              <select value={scope.l1 ?? ''} onChange={event => setL1(event.target.value || null)} className="max-w-64 rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-medium text-slate-700 outline-none focus:border-orange-300">
                <option value="">All L1</option>
                {segmentOptions.l1.map(option => <option key={option.name} value={option.name}>{option.name} ({option.count})</option>)}
              </select>
            </label>
          )}

          {scope.l1 && segmentOptions.l2.length > 0 && (
            <label className="flex shrink-0 items-center gap-2 text-[11px] text-slate-400">
              L2
              <select value={scope.l2 ?? ''} onChange={event => setL2(event.target.value || null)} className="max-w-64 rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-medium text-slate-700 outline-none focus:border-orange-300">
                <option value="">All L2</option>
                {segmentOptions.l2.map(option => <option key={option.name} value={option.name}>{option.name} ({option.count})</option>)}
              </select>
            </label>
          )}

          {scope.l2 && segmentOptions.l3.length > 0 && (
            <label className="flex shrink-0 items-center gap-2 text-[11px] text-slate-400">
              L3
              <select value={scope.l3 ?? ''} onChange={event => setL3(event.target.value || null)} className="max-w-64 rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-medium text-slate-700 outline-none focus:border-orange-300">
                <option value="">All L3</option>
                {segmentOptions.l3.map(option => <option key={option.name} value={option.name}>{option.name} ({option.count})</option>)}
              </select>
            </label>
          )}

          {(scope.l1 || scope.l2 || scope.l3) && (
            <button onClick={() => setIndustry(scope.industry)} className="shrink-0 text-[11px] font-medium text-slate-400 hover:text-slate-700">Clear path</button>
          )}

          <div className="ml-auto flex shrink-0 items-center gap-2">
            {(view === 'companies' || view === 'saved') && (
              <>
                <select value={sortMode} onChange={event => setSortMode(event.target.value as SortMode)} className="rounded-lg border border-slate-200 bg-white px-2 py-1.5 text-xs text-slate-600 outline-none">
                  {query && <option value="relevance">Best match</option>}
                  <option value="newest">Newest batch</option>
                  <option value="founderFit">Founder fit: best first</option>
                  <option value="founderRisk">Founder fit: riskiest first</option>
                  <option value="crowding">Most crowded cluster</option>
                  <option value="name">Company name</option>
                  <option value="team">Largest team</option>
                </select>
                <button onClick={() => setFilterOpen(true)} className="flex items-center gap-1.5 rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-medium text-slate-600 hover:border-slate-300">
                  Filters {activeFilterCount > 0 && <span className="rounded-full bg-orange-500 px-1.5 text-[9px] text-white">{activeFilterCount}</span>}
                </button>
              </>
            )}
          </div>
        </div>
      </header>

      <main className="min-h-0 flex-1 overflow-y-auto">
        {loading ? (
          <div className="flex h-full items-center justify-center"><div className="h-7 w-7 animate-spin rounded-full border-2 border-orange-500 border-t-transparent" /></div>
        ) : view === 'landscape' ? (
          <MarketOverview companies={companies} scope={scope} onBrowseCompanies={() => changeView('companies')} />
        ) : (
          <div className="mx-auto w-full max-w-[1500px] px-4 py-6 lg:px-6 lg:py-7">
            <section className="mb-5 flex flex-col gap-4 border-b border-slate-200 pb-5 sm:flex-row sm:items-end sm:justify-between">
              <div>
                <p className="text-[10px] font-semibold uppercase tracking-[0.14em] text-orange-600">{view === 'saved' ? 'Local research list' : 'Company directory'}</p>
                <h1 className="mt-1.5 text-xl font-semibold text-slate-950">{view === 'saved' ? 'Saved companies' : scopeLabel(scope)}</h1>
                <p className="mt-1 text-xs text-slate-500">
                  {filtered.length.toLocaleString()} {filtered.length === 1 ? 'company' : 'companies'}
                  {scopePath(scope).length > 1 ? ` in ${scopePath(scope).join(' / ')}` : ''}
                </p>
              </div>
              <div className="flex items-center gap-4">
                {view === 'saved' && saved.length > 0 && <button onClick={exportSaved} className="rounded-lg border border-slate-200 bg-white px-3 py-2 text-xs font-semibold text-slate-600 hover:border-slate-300">Export CSV</button>}
                <div className="hidden items-center gap-4 sm:flex">
                  <div><p className="text-sm font-semibold text-slate-900">{percent(marketAnalytics.activeRate)}</p><p className="text-[10px] text-slate-400">active</p></div>
                  <div><p className="text-sm font-semibold text-slate-900">{percent(marketAnalytics.inactiveRate)}</p><p className="text-[10px] text-slate-400">inactive</p></div>
                  <div><p className="text-sm font-semibold text-slate-900">{percent(marketAnalytics.acquiredRate)}</p><p className="text-[10px] text-slate-400">acquired</p></div>
                </div>
              </div>
            </section>

            {filtered.length === 0 ? (
              <div className="flex min-h-80 flex-col items-center justify-center rounded-2xl border border-dashed border-slate-300 bg-white px-6 text-center">
                <p className="text-sm font-semibold text-slate-800">{view === 'saved' && saved.length === 0 ? 'Your research list is empty' : 'No companies match this scope'}</p>
                <p className="mt-1 max-w-sm text-xs leading-5 text-slate-500">{view === 'saved' && saved.length === 0 ? 'Save companies from any card. They stay in this browser and can be exported later.' : 'Try clearing the search, market path, or company filters.'}</p>
                {view === 'saved' && <button onClick={() => changeView('companies')} className="mt-4 rounded-lg bg-slate-900 px-3.5 py-2 text-xs font-semibold text-white">Browse companies</button>}
              </div>
            ) : (
              <>
                <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3 2xl:grid-cols-4">
                  {visible.map(company => {
                    const clusterKey = company.market_industries.segment?.l3 || company.market_industries.segment?.l2 || company.market_industries.segment?.l1 || 'Unclassified'
                    return <CompanyCard key={company.slug} company={company} selected={company.slug === selectedSlug} saved={saved.includes(company.slug)} compared={compare.includes(company.slug)} peerCount={clusterCounts.get(clusterKey)} onClick={() => openCompany(company.slug)} onSave={() => toggleSaved(company.slug)} onCompare={() => toggleCompare(company.slug)} onFounderFit={() => setFitSlug(company.slug)} />
                  })}
                </div>
              </>
            )}

            {visible.length < filtered.length && (
              <div className="flex justify-center py-8"><button onClick={() => setPage(current => current + 1)} className="rounded-lg border border-slate-200 bg-white px-4 py-2 text-xs font-semibold text-slate-600 hover:border-slate-300">Load {Math.min(PAGE_SIZE, filtered.length - visible.length)} more</button></div>
            )}
          </div>
        )}
      </main>

      {filterOpen && (
        <div className="fixed inset-0 z-50 bg-slate-950/30" onClick={() => setFilterOpen(false)}>
          <aside className="ml-auto flex h-full w-full max-w-xs flex-col bg-white shadow-2xl" onClick={event => event.stopPropagation()}>
            <div className="flex items-center justify-between border-b border-slate-200 px-4 py-4">
              <div><p className="text-sm font-semibold text-slate-900">Company filters</p><p className="mt-0.5 text-[11px] text-slate-400">Within {scopeLabel(scope)}</p></div>
              <button onClick={() => setFilterOpen(false)} className="rounded-md p-1.5 text-slate-400 hover:bg-slate-100">×</button>
            </div>
            <FilterSidebar companies={marketScopedCompanies} filters={filters} onChange={handleFilterChange} />
            <div className="flex gap-2 border-t border-slate-200 p-4">
              <button onClick={() => setFilters(emptyFilters())} className="flex-1 rounded-lg border border-slate-200 px-3 py-2 text-xs font-semibold text-slate-600">Clear</button>
              <button onClick={() => setFilterOpen(false)} className="flex-1 rounded-lg bg-slate-900 px-3 py-2 text-xs font-semibold text-white">Show {filtered.length.toLocaleString()}</button>
            </div>
          </aside>
        </div>
      )}

      {selectedCompany && (
        <div className="fixed inset-0 z-50 flex justify-end bg-slate-950/25" onClick={() => setSelectedSlug(null)}>
          <aside className="h-full w-full max-w-2xl overflow-hidden bg-white shadow-2xl" onClick={event => event.stopPropagation()}>
            <CompanyDetail company={selectedCompany} onClose={() => setSelectedSlug(null)} />
          </aside>
        </div>
      )}

      {fitCompany && <FounderFitDetail company={fitCompany} onClose={() => setFitSlug(null)} />}

      {compareCompanies.length > 0 && !compareOpen && (
        <div className="fixed bottom-4 left-1/2 z-40 flex max-w-[calc(100vw-2rem)] -translate-x-1/2 items-center gap-3 rounded-xl border border-slate-700 bg-slate-900 px-3 py-2.5 text-white shadow-xl">
          <div className="flex -space-x-1.5">{compareCompanies.map(company => <span key={company.slug} title={company.name} className="flex h-7 w-7 items-center justify-center rounded-full border-2 border-slate-900 bg-orange-500 text-[9px] font-bold">{company.name.slice(0, 2).toUpperCase()}</span>)}</div>
          <span className="hidden text-xs text-slate-300 sm:block">{compareCompanies.length} of 4 selected</span>
          <button onClick={() => setCompareOpen(true)} className="rounded-lg bg-white px-3 py-1.5 text-xs font-semibold text-slate-900">Compare now</button>
          <button onClick={() => setCompare([])} className="text-lg leading-none text-slate-400 hover:text-white" aria-label="Clear comparison">×</button>
        </div>
      )}

      {compareOpen && <ComparePanel companies={compareCompanies} onClose={() => setCompareOpen(false)} onRemove={toggleCompare} onOpenCompany={slug => { setCompareOpen(false); openCompany(slug) }} />}
    </div>
  )
}
