import { Company } from '../types'

interface Props {
  companies: Company[]
  onClose: () => void
  onRemove: (slug: string) => void
  onOpenCompany: (slug: string) => void
}

function Logo({ company }: { company: Company }) {
  return company.logo_url ? (
    <img src={company.logo_url} alt="" className="h-10 w-10 rounded-lg border border-slate-200 object-contain" />
  ) : (
    <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-slate-100 text-xs font-bold text-slate-600">{company.name.slice(0, 2).toUpperCase()}</div>
  )
}

function Value({ children }: { children: React.ReactNode }) {
  return <div className="min-h-12 border-b border-r border-slate-200 px-4 py-3 text-xs leading-5 text-slate-700 last:border-r-0">{children || <span className="text-slate-300">Not available</span>}</div>
}

export default function ComparePanel({ companies, onClose, onRemove, onOpenCompany }: Props) {
  const sharedL1 = companies.length > 1 && companies.every(company => company.market_industries.segment?.l1 === companies[0].market_industries.segment?.l1)
  const sharedL2 = sharedL1 && companies.every(company => company.market_industries.segment?.l2 === companies[0].market_industries.segment?.l2)
  const sharedL3 = sharedL2 && companies.every(company => company.market_industries.segment?.l3 === companies[0].market_industries.segment?.l3)
  const sharedBucket = sharedL3
    ? companies[0].market_industries.segment?.l3
    : sharedL2
      ? companies[0].market_industries.segment?.l2
      : sharedL1
        ? companies[0].market_industries.segment?.l1
        : null

  return (
    <div className="fixed inset-0 z-[80] flex items-end justify-center bg-slate-950/35 p-0 backdrop-blur-[2px] sm:items-center sm:p-6" role="dialog" aria-modal="true" aria-label="Compare companies">
      <div className="flex max-h-[94vh] w-full max-w-6xl flex-col overflow-hidden rounded-t-2xl bg-white shadow-2xl sm:rounded-2xl">
        <div className="flex items-start justify-between gap-4 border-b border-slate-200 px-5 py-4 sm:px-6">
          <div>
            <p className="text-[10px] font-semibold uppercase tracking-[0.14em] text-orange-600">Company comparison</p>
            <h2 className="mt-1 text-lg font-semibold text-slate-900">Compare the ideas, not just the logos</h2>
            <p className="mt-1 text-xs text-slate-500">{sharedBucket ? `Shared market: ${sharedBucket}` : 'These companies span different markets. Compare with that context in mind.'}</p>
          </div>
          <button onClick={onClose} className="rounded-lg p-2 text-slate-400 hover:bg-slate-100 hover:text-slate-700" aria-label="Close comparison">
            <svg className="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M6 6l12 12M18 6L6 18" strokeWidth="2" strokeLinecap="round" /></svg>
          </button>
        </div>

        <div className="overflow-auto">
          <div className="grid min-w-[760px]" style={{ gridTemplateColumns: `140px repeat(${companies.length}, minmax(190px, 1fr))` }}>
            <div className="border-b border-r border-slate-200 bg-slate-50" />
            {companies.map(company => (
              <div key={company.slug} className="border-b border-r border-slate-200 p-4 last:border-r-0">
                <div className="flex items-start justify-between gap-2">
                  <Logo company={company} />
                  <button onClick={() => onRemove(company.slug)} className="text-[10px] font-medium text-slate-400 hover:text-red-600">Remove</button>
                </div>
                <button onClick={() => onOpenCompany(company.slug)} className="mt-3 text-left">
                  <p className="text-sm font-semibold text-slate-900 hover:text-orange-600">{company.name}</p>
                  <p className="mt-1 line-clamp-2 text-[11px] leading-4 text-slate-500">{company.tagline || company.description || 'No description available'}</p>
                </button>
              </div>
            ))}

            <RowLabel>Status</RowLabel>{companies.map(company => <Value key={company.slug}>{company.status}</Value>)}
            <RowLabel>YC batch</RowLabel>{companies.map(company => <Value key={company.slug}>{company.batch_name || company.batch}</Value>)}
            <RowLabel>Team</RowLabel>{companies.map(company => <Value key={company.slug}>{company.team_size != null ? `${company.team_size} people` : null}</Value>)}
            <RowLabel>Location</RowLabel>{companies.map(company => <Value key={company.slug}>{company.location}</Value>)}
            <RowLabel>Industry</RowLabel>{companies.map(company => <Value key={company.slug}>{company.market_industries.primary}</Value>)}
            <RowLabel>L1 market</RowLabel>{companies.map(company => <Value key={company.slug}>{company.market_industries.segment?.l1}</Value>)}
            <RowLabel>L2 workflow</RowLabel>{companies.map(company => <Value key={company.slug}>{company.market_industries.segment?.l2}</Value>)}
            <RowLabel>L3 cluster</RowLabel>{companies.map(company => <Value key={company.slug}>{company.market_industries.segment?.l3}</Value>)}
            <RowLabel>What it does</RowLabel>{companies.map(company => <Value key={company.slug}>{company.description || company.tagline}</Value>)}
          </div>
        </div>
      </div>
    </div>
  )
}

function RowLabel({ children }: { children: React.ReactNode }) {
  return <div className="border-b border-r border-slate-200 bg-slate-50 px-4 py-3 text-[10px] font-semibold uppercase tracking-[0.1em] text-slate-400">{children}</div>
}
