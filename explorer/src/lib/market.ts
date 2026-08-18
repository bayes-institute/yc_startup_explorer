import { Company, MarketScope } from '../types'

export interface MarketMetric {
  name: string
  count: number
  share: number
  active: number
  inactive: number
  acquired: number
  publicCount: number
  activeRate: number
  inactiveRate: number
}

export interface MarketAnalytics {
  total: number
  active: number
  inactive: number
  acquired: number
  publicCount: number
  activeRate: number
  inactiveRate: number
  acquiredRate: number
  topThreeShare: number
  concentration: 'Concentrated' | 'Balanced' | 'Fragmented'
}

export type SegmentLevel = 'industry' | 'l1' | 'l2' | 'l3'

export function companyMatchesScope(company: Company, scope: MarketScope): boolean {
  const segment = company.market_industries.segment
  if (scope.industry && company.market_industries.primary !== scope.industry) return false
  if (scope.l1 && segment?.l1 !== scope.l1) return false
  if (scope.l2 && segment?.l2 !== scope.l2) return false
  if (scope.l3 && segment?.l3 !== scope.l3) return false
  return true
}

export function groupByLevel(companies: Company[], level: SegmentLevel): MarketMetric[] {
  const groups = new Map<string, Company[]>()

  for (const company of companies) {
    const segment = company.market_industries.segment
    const name = level === 'industry'
      ? company.market_industries.primary
      : level === 'l1'
        ? segment?.l1
        : level === 'l2'
          ? segment?.l2
          : segment?.l3

    if (!name) continue
    const current = groups.get(name) ?? []
    current.push(company)
    groups.set(name, current)
  }

  return [...groups.entries()]
    .map(([name, members]) => metricFor(name, members, companies.length))
    .sort((a, b) => b.count - a.count || a.name.localeCompare(b.name))
}

export function analyticsFor(companies: Company[], childLevel?: SegmentLevel): MarketAnalytics {
  const total = companies.length
  const active = companies.filter(company => company.status === 'Active').length
  const inactive = companies.filter(company => company.status === 'Inactive').length
  const acquired = companies.filter(company => company.status === 'Acquired').length
  const publicCount = companies.filter(company => company.status === 'Public').length
  const groups = childLevel ? groupByLevel(companies, childLevel) : []
  const topThreeShare = groups.slice(0, 3).reduce((sum, group) => sum + group.share, 0)

  return {
    total,
    active,
    inactive,
    acquired,
    publicCount,
    activeRate: rate(active, total),
    inactiveRate: rate(inactive, total),
    acquiredRate: rate(acquired, total),
    topThreeShare,
    concentration: topThreeShare >= 70 ? 'Concentrated' : topThreeShare >= 45 ? 'Balanced' : 'Fragmented',
  }
}

export function deepestAvailableLevel(scope: MarketScope): SegmentLevel {
  if (scope.l2) return 'l3'
  if (scope.l1) return 'l2'
  return 'l1'
}

export function scopeLabel(scope: MarketScope): string {
  return scope.l3 || scope.l2 || scope.l1 || scope.industry || 'All industries'
}

export function scopePath(scope: MarketScope): string[] {
  return [scope.industry, scope.l1, scope.l2, scope.l3].filter((value): value is string => Boolean(value))
}

export function percent(value: number): string {
  if (value > 0 && value < 1) return '<1%'
  return `${Math.round(value)}%`
}

function metricFor(name: string, companies: Company[], parentTotal: number): MarketMetric {
  const count = companies.length
  const active = companies.filter(company => company.status === 'Active').length
  const inactive = companies.filter(company => company.status === 'Inactive').length
  const acquired = companies.filter(company => company.status === 'Acquired').length
  const publicCount = companies.filter(company => company.status === 'Public').length

  return {
    name,
    count,
    share: rate(count, parentTotal),
    active,
    inactive,
    acquired,
    publicCount,
    activeRate: rate(active, count),
    inactiveRate: rate(inactive, count),
  }
}

function rate(value: number, total: number): number {
  return total ? (value / total) * 100 : 0
}
