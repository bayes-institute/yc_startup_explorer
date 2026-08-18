import { ReactNode, useEffect, useState } from 'react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { Company } from '../types'

interface Props {
  company: Company
  onClose: () => void
}

function Logo({ company }: { company: Company }) {
  const [error, setError] = useState(false)
  const initials = company.name.slice(0, 2).toUpperCase()

  if (!error && company.logo_url) {
    return (
      <img
        src={company.logo_url}
        alt={company.name}
        className="w-12 h-12 object-contain rounded-lg border border-slate-100"
        onError={() => setError(true)}
      />
    )
  }
  return (
    <div className="w-12 h-12 rounded-lg bg-slate-100 flex items-center justify-center
      text-slate-600 text-sm font-bold border border-slate-200">
      {initials}
    </div>
  )
}

function MetaBadge({ label, value }: { label: string; value: string }) {
  return (
    <div className="flex flex-col items-center px-3 py-2 bg-slate-50 rounded-lg border border-slate-100 min-w-[64px]">
      <span className="text-[10px] text-slate-400 uppercase tracking-wide font-medium">{label}</span>
      <span className="text-sm font-semibold text-slate-800 mt-0.5">{value}</span>
    </div>
  )
}

function ExternalLink({ href, children }: { href: string; children: ReactNode }) {
  return (
    <a
      href={href}
      target="_blank"
      rel="noopener noreferrer"
      className="inline-flex items-center gap-1.5 text-xs text-slate-600 hover:text-orange-600
        border border-slate-200 rounded-lg px-2.5 py-1.5 hover:border-orange-300 transition-colors"
    >
      {children}
    </a>
  )
}

export default function CompanyDetail({ company, onClose }: Props) {
  const [analysis, setAnalysis] = useState<string | null>(null)
  const [loadingAnalysis, setLoadingAnalysis] = useState(false)

  useEffect(() => {
    if (!company.has_analysis) {
      setAnalysis(null)
      return
    }
    setLoadingAnalysis(true)
    setAnalysis(null)

    fetch(`/analysis/${company.slug}.md`)
      .then(r => r.text())
      .then(text => {
        setAnalysis(text)
        setLoadingAnalysis(false)
      })
      .catch(() => {
        setAnalysis(null)
        setLoadingAnalysis(false)
      })
  }, [company.slug, company.has_analysis])

  const batchColorClass = company.batch
    ? company.batch[0] === 'W'
      ? 'bg-blue-50 text-blue-700 border-blue-200'
      : 'bg-amber-50 text-amber-700 border-amber-200'
    : ''

  return (
    <div className="flex flex-col h-full">
      {/* Sticky header */}
      <div className="shrink-0 sticky top-0 bg-white z-10 border-b border-slate-200">
        <div className="px-5 py-4">
          <div className="flex items-start gap-3">
            <Logo company={company} />
            <div className="flex-1 min-w-0 pt-0.5">
              <div className="flex items-center gap-2 flex-wrap">
                <h1 className="text-lg font-bold text-slate-900 leading-tight">
                  {company.name}
                </h1>
                {company.batch && (
                  <span className={`text-xs font-medium px-2 py-0.5 rounded border ${batchColorClass}`}>
                    {company.batch_name || company.batch}
                  </span>
                )}
              </div>
              {company.tagline && (
                <p className="mt-1 text-sm text-slate-500 leading-relaxed">{company.tagline}</p>
              )}
            </div>
            <button
              onClick={onClose}
              className="shrink-0 p-1.5 rounded-lg text-slate-400 hover:text-slate-600
                hover:bg-slate-100 transition-colors"
              aria-label="Close"
            >
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>

          {/* Meta badges */}
          <div className="mt-3 flex flex-wrap gap-2">
            {company.status && <MetaBadge label="Status" value={company.status} />}
            {company.year_founded && <MetaBadge label="Founded" value={String(company.year_founded)} />}
            {company.team_size != null && (
              <MetaBadge label="Team" value={`${company.team_size} people`} />
            )}
            {company.location && (
              <MetaBadge label="Location" value={company.location.split(',')[0]} />
            )}
          </div>

          {/* External links */}
          <div className="mt-3 flex flex-wrap gap-2">
            {company.website && (
              <ExternalLink href={company.website}>
                <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                    d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9" />
                </svg>
                Website
              </ExternalLink>
            )}
            {company.linkedin && (
              <ExternalLink href={company.linkedin}>
                <svg className="w-3.5 h-3.5" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z" />
                </svg>
                LinkedIn
              </ExternalLink>
            )}
            {company.twitter && (
              <ExternalLink href={company.twitter}>
                <svg className="w-3.5 h-3.5" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z" />
                </svg>
                Twitter / X
              </ExternalLink>
            )}
          </div>

          {/* Founders */}
          {company.founders.length > 0 && (
            <div className="mt-3 flex flex-wrap gap-2">
              {company.founders.map((f, i) => (
                <span key={i} className="text-xs text-slate-600 bg-slate-50 border border-slate-100
                  rounded-full px-3 py-1">
                  {f.name}{f.role ? ` · ${f.role}` : ''}
                </span>
              ))}
            </div>
          )}

          {/* Market industry tags */}
          {(company.market_industries.primary || company.market_industries.secondary) && (
            <div className="mt-3 flex flex-wrap gap-1.5">
              {company.market_industries.primary && (
                <span className="text-xs px-2 py-0.5 rounded-full bg-orange-50 text-orange-700
                  border border-orange-200 font-medium">
                  {company.market_industries.primary}
                </span>
              )}
              {company.market_industries.secondary && (
                <span className="text-xs px-2 py-0.5 rounded-full bg-slate-100 text-slate-700
                  border border-slate-200 font-medium">
                  {company.market_industries.secondary}
                </span>
              )}
            </div>
          )}
        </div>
      </div>

      {/* Analysis content */}
      <div className="flex-1 overflow-y-auto px-5 py-6">
        {loadingAnalysis && (
          <div className="flex items-center gap-2 text-slate-400 text-sm">
            <div className="w-4 h-4 border-2 border-orange-400 border-t-transparent rounded-full animate-spin" />
            Loading analysis...
          </div>
        )}

        {!loadingAnalysis && !analysis && company.has_analysis && (
          <p className="text-sm text-slate-400">Could not load analysis file.</p>
        )}

        {!loadingAnalysis && !company.has_analysis && (
          <p className="text-sm text-slate-400 italic">No analysis available for this company.</p>
        )}

        {analysis && (
          <div className="prose prose-slate prose-sm max-w-none
            prose-headings:font-bold
            prose-h1:text-xl prose-h1:mt-0 prose-h1:mb-4
            prose-h2:text-base prose-h2:mt-8 prose-h2:mb-3
            prose-h2:pb-2 prose-h2:border-b prose-h2:border-slate-200
            prose-h3:text-sm prose-h3:mt-6 prose-h3:mb-2
            prose-p:text-slate-600 prose-p:leading-relaxed
            prose-li:text-slate-600
            prose-strong:text-slate-800 prose-strong:font-semibold
            prose-a:text-orange-600 prose-a:no-underline hover:prose-a:underline
            prose-hr:border-slate-200
            prose-blockquote:border-orange-400 prose-blockquote:text-slate-500
          ">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>
              {analysis}
            </ReactMarkdown>
          </div>
        )}
      </div>
    </div>
  )
}
