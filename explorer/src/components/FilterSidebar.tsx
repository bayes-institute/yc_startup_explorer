import { ReactNode, useMemo, useState } from 'react'
import { ActiveFilters, Company, FounderFitVerdict } from '../types'
import { FOUNDER_FIT_LABELS, FOUNDER_FIT_ORDER, founderFitVerdict } from '../lib/founderFit'

interface Props {
  companies: Company[]
  filters: ActiveFilters
  onChange: <K extends keyof ActiveFilters>(key: K, value: ActiveFilters[K]) => void
}

function parseBatchScore(batch: string): number {
  const season = batch[0] === 'S' ? 1 : 0
  return parseInt(batch.slice(1), 10) * 2 + season
}

function Section({ title, children, defaultOpen = true }: { title: string; children: ReactNode; defaultOpen?: boolean }) {
  const [open, setOpen] = useState(defaultOpen)
  return (
    <section className="border-b border-slate-100">
      <button onClick={() => setOpen(value => !value)} className="flex w-full items-center justify-between px-4 py-3 text-[10px] font-semibold uppercase tracking-[0.13em] text-slate-500 hover:text-slate-800">
        {title}
        <svg className={`h-3.5 w-3.5 transition-transform ${open ? 'rotate-180' : ''}`} viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M6 9l6 6 6-6" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" /></svg>
      </button>
      {open && <div className="pb-3">{children}</div>}
    </section>
  )
}

function CheckboxItem({ label, count, checked, onChange }: { label: string; count: number; checked: boolean; onChange: () => void }) {
  return (
    <label className="group flex cursor-pointer items-center gap-2.5 px-4 py-1.5 hover:bg-slate-50">
      <input type="checkbox" checked={checked} onChange={onChange} className="h-3.5 w-3.5 rounded border-slate-300 text-orange-500 focus:ring-orange-400" />
      <span className={`min-w-0 flex-1 truncate text-xs ${checked ? 'font-medium text-slate-900' : 'text-slate-600'}`}>{label}</span>
      <span className="text-[10px] tabular-nums text-slate-400">{count}</span>
    </label>
  )
}

const TEAM_SIZE_OPTIONS = [
  { label: '1 to 10', value: 'tiny' },
  { label: '11 to 50', value: 'small' },
  { label: '51 to 200', value: 'mid' },
  { label: '200+', value: 'large' },
]

export default function FilterSidebar({ companies, filters, onChange }: Props) {
  const { batches, statuses, countries, founderFits } = useMemo(() => {
    const batchMap = new Map<string, number>()
    const statusMap = new Map<string, number>()
    const countryMap = new Map<string, number>()
    const founderFitMap = new Map<FounderFitVerdict, number>()

    for (const company of companies) {
      if (company.batch) batchMap.set(company.batch, (batchMap.get(company.batch) ?? 0) + 1)
      if (company.status) statusMap.set(company.status, (statusMap.get(company.status) ?? 0) + 1)
      if (company.country) countryMap.set(company.country, (countryMap.get(company.country) ?? 0) + 1)
      const verdict = founderFitVerdict(company)
      founderFitMap.set(verdict, (founderFitMap.get(verdict) ?? 0) + 1)
    }

    return {
      batches: [...batchMap.entries()].sort((a, b) => parseBatchScore(b[0]) - parseBatchScore(a[0])),
      statuses: [...statusMap.entries()].sort((a, b) => b[1] - a[1]),
      countries: [...countryMap.entries()].sort((a, b) => b[1] - a[1]).slice(0, 30),
      founderFits: FOUNDER_FIT_ORDER
        .map(verdict => [verdict, founderFitMap.get(verdict) ?? 0] as [FounderFitVerdict, number])
        .filter(([, count]) => count > 0),
    }
  }, [companies])

  function toggleSet<T extends string>(set: Set<T>, value: T): Set<T> {
    const next = new Set(set)
    next.has(value) ? next.delete(value) : next.add(value)
    return next
  }

  return (
    <div className="flex-1 overflow-y-auto text-sm">
      <div className="px-4 pb-3 pt-4">
        <p className="text-xs font-semibold text-slate-800">Refine companies</p>
        <p className="mt-1 text-[11px] leading-4 text-slate-400">Filters apply after the market scope.</p>
      </div>
      <Section title="Status">
        {statuses.map(([status, count]) => <CheckboxItem key={status} label={status} count={count} checked={filters.statuses.has(status)} onChange={() => onChange('statuses', toggleSet(filters.statuses, status))} />)}
      </Section>
      <Section title="Founder fit">
        {founderFits.map(([verdict, count]) => (
          <CheckboxItem
            key={verdict}
            label={FOUNDER_FIT_LABELS[verdict]}
            count={count}
            checked={filters.founderFit.has(verdict)}
            onChange={() => onChange('founderFit', toggleSet(filters.founderFit, verdict))}
          />
        ))}
      </Section>
      <Section title="YC batch" defaultOpen={false}>
        <div className="max-h-56 overflow-y-auto">
          {batches.map(([batch, count]) => <CheckboxItem key={batch} label={batch} count={count} checked={filters.batches.has(batch)} onChange={() => onChange('batches', toggleSet(filters.batches, batch))} />)}
        </div>
      </Section>
      <Section title="Country" defaultOpen={false}>
        <div className="max-h-64 overflow-y-auto">
          {countries.map(([country, count]) => <CheckboxItem key={country} label={country} count={count} checked={filters.countries.has(country)} onChange={() => onChange('countries', toggleSet(filters.countries, country))} />)}
        </div>
      </Section>
      <Section title="Team size" defaultOpen={false}>
        {TEAM_SIZE_OPTIONS.map(option => (
          <label key={option.value} className="flex cursor-pointer items-center gap-2.5 px-4 py-1.5 hover:bg-slate-50">
            <input type="radio" name="teamSize" checked={filters.teamSize === option.value} onChange={() => onChange('teamSize', filters.teamSize === option.value ? null : option.value)} className="h-3.5 w-3.5 border-slate-300 text-orange-500 focus:ring-orange-400" />
            <span className={`text-xs ${filters.teamSize === option.value ? 'font-medium text-slate-900' : 'text-slate-600'}`}>{option.label}</span>
          </label>
        ))}
      </Section>
    </div>
  )
}
