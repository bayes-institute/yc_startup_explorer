import { useState } from 'react'
import { Company } from '../types'
import { FOUNDER_FIT_SHORT_LABELS, FOUNDER_FIT_STYLES, founderFitVerdict } from '../lib/founderFit'

interface Props {
  company: Company
  selected: boolean
  onClick: () => void
  saved: boolean
  compared: boolean
  onSave: () => void
  onCompare: () => void
  onFounderFit: () => void
  peerCount?: number
}

const BATCH_COLORS: Record<string, string> = {
  W: 'bg-blue-50 text-blue-700 border-blue-200',
  S: 'bg-amber-50 text-amber-700 border-amber-200',
}

function Logo({ company }: { company: Company }) {
  const [error, setError] = useState(false)
  if (!error && company.logo_url) {
    return <img src={company.logo_url} alt="" className="h-10 w-10 shrink-0 rounded-lg border border-slate-100 object-contain" onError={() => setError(true)} />
  }
  return <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-slate-100 text-[11px] font-bold text-slate-600">{company.name.slice(0, 2).toUpperCase()}</div>
}

function statusDot(status: string | null) {
  if (status === 'Active') return 'bg-emerald-500'
  if (status === 'Acquired') return 'bg-sky-500'
  if (status === 'Public') return 'bg-violet-500'
  return 'bg-slate-400'
}

export default function CompanyCard({ company, selected, onClick, saved, compared, onSave, onCompare, onFounderFit, peerCount }: Props) {
  const batchColor = company.batch ? BATCH_COLORS[company.batch[0]] ?? 'border-slate-200 bg-slate-50 text-slate-600' : ''
  const segment = company.market_industries.segment
  const path = [segment?.l1, segment?.l2, segment?.l3].filter(Boolean).join(' / ')
  const founderFit = founderFitVerdict(company)

  return (
    <article className={`group rounded-xl border bg-white transition-all ${selected ? 'border-orange-400 ring-1 ring-orange-200' : 'border-slate-200 hover:border-slate-300 hover:shadow-sm'}`}>
      <button onClick={onClick} className="block w-full p-4 text-left">
        <div className="flex items-start gap-3">
          <Logo company={company} />
          <div className="min-w-0 flex-1">
            <div className="flex items-center gap-2">
              <h3 className="truncate text-sm font-semibold text-slate-900">{company.name}</h3>
              {company.batch && <span className={`shrink-0 rounded border px-1.5 py-0.5 text-[9px] font-semibold ${batchColor}`}>{company.batch}</span>}
            </div>
            <p className="mt-1 line-clamp-2 min-h-8 text-xs leading-4 text-slate-500">{company.tagline || company.description || 'No description available'}</p>
          </div>
        </div>

        <div className="mt-3 rounded-lg bg-slate-50 px-2.5 py-2">
          <div className="flex min-w-0 flex-wrap items-center gap-1.5">
            {company.market_industries.primary && <span className="shrink-0 text-[10px] font-semibold text-orange-700">{company.market_industries.primary}</span>}
            {company.market_industries.secondary && <span className="shrink-0 rounded-full bg-white px-1.5 py-0.5 text-[9px] font-medium text-slate-500 ring-1 ring-slate-200">{company.market_industries.secondary}</span>}
            {path && <span className="min-w-0 flex-1 truncate text-[10px] text-slate-500">/ {path}</span>}
          </div>
          {peerCount != null && segment?.l3 && <p className="mt-1 text-[10px] text-slate-400">{peerCount} companies in this idea cluster</p>}
        </div>

        <div className="mt-3 flex items-center gap-3 text-[10px] text-slate-400">
          {company.status && <span className="flex items-center gap-1.5"><span className={`h-1.5 w-1.5 rounded-full ${statusDot(company.status)}`} />{company.status}</span>}
          {company.city && <span className="truncate">{company.city}{company.country ? `, ${company.country}` : ''}</span>}
          {company.team_size != null && <span className="ml-auto shrink-0">Team {company.team_size}</span>}
        </div>
      </button>

      <div className="flex flex-wrap items-center gap-y-1 border-t border-slate-100 px-2 py-1.5">
        <button onClick={onSave} className={`flex items-center gap-1.5 rounded-md px-2 py-1.5 text-[11px] font-medium ${saved ? 'bg-orange-50 text-orange-700' : 'text-slate-400 hover:bg-slate-50 hover:text-slate-700'}`} aria-label={saved ? `Remove ${company.name} from saved companies` : `Save ${company.name}`}>
          <svg className="h-3.5 w-3.5" viewBox="0 0 24 24" fill={saved ? 'currentColor' : 'none'} stroke="currentColor"><path d="M6 4.75A1.75 1.75 0 017.75 3h8.5A1.75 1.75 0 0118 4.75V21l-6-3.5L6 21V4.75z" strokeWidth="1.7" strokeLinejoin="round" /></svg>
          {saved ? 'Saved' : 'Save'}
        </button>
        <button onClick={onCompare} className={`ml-1 flex items-center gap-1.5 rounded-md px-2 py-1.5 text-[11px] font-medium ${compared ? 'bg-slate-100 text-slate-900' : 'text-slate-400 hover:bg-slate-50 hover:text-slate-700'}`} aria-label={compared ? `Remove ${company.name} from comparison` : `Compare ${company.name}`}>
          <svg className="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M7 4v16M17 4v16M4 7h6M14 17h6" strokeWidth="1.7" strokeLinecap="round" /></svg>
          {compared ? 'Added' : 'Compare'}
        </button>
        <button onClick={onFounderFit} className={`ml-1 flex items-center gap-1.5 rounded-md px-2 py-1.5 text-[11px] font-medium ${FOUNDER_FIT_STYLES[founderFit]}`} aria-label={`Open founder fit for ${company.name}`}>
          <svg className="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 4l2.4 4.9 5.4.8-3.9 3.8.9 5.4L12 16.4 7.2 18.9l.9-5.4-3.9-3.8 5.4-.8L12 4z" strokeWidth="1.6" strokeLinejoin="round" /></svg>
          {FOUNDER_FIT_SHORT_LABELS[founderFit]}
        </button>
        <span className="ml-auto px-2 text-[10px] text-slate-300 group-hover:text-slate-400">Open details</span>
      </div>
    </article>
  )
}
