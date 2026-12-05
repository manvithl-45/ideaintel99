import { BarChart3, Info } from 'lucide-react'

export default function MarketFeasibilitySection({ data }) {
  if (!data) return null

  const cards = [
    { label: 'Target Audience', value: data.target_audience },
    { label: 'Potential Users', value: data.potential_users },
    { label: 'Problem Severity', value: data.problem_severity },
    { label: 'Potential Demand', value: data.potential_demand },
    { label: 'Technical Feasibility', value: data.technical_feasibility },
    { label: 'Financial Feasibility', value: data.financial_feasibility },
    { label: 'Operational Feasibility', value: data.operational_feasibility },
  ]

  const lists = [
    { label: 'Existing Alternatives', items: data.existing_alternatives },
    { label: 'Adoption Barriers', items: data.adoption_barriers },
    { label: 'Possible Revenue Models', items: data.possible_revenue_models },
    { label: 'Market Opportunities', items: data.market_opportunities },
    { label: 'Regulatory Considerations', items: data.regulatory_considerations },
  ]

  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <BarChart3 className="h-5 w-5 text-blue-600" />
          Market &amp; Feasibility Analysis
        </div>
        <div className="mt-2 flex items-start gap-2 rounded-xl bg-slate-50 p-3 text-xs text-slate-600">
          <Info className="h-4 w-4 text-blue-600 shrink-0 mt-0.5" />
          <span>{data.data_availability_note}</span>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        {cards.map((c) => (
          <div key={c.label} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
            <div className="text-xs font-semibold uppercase tracking-wider text-slate-400">{c.label}</div>
            <p className="mt-1.5 text-sm text-slate-700 leading-relaxed">{c.value}</p>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        {lists.map((l) => (
          <div key={l.label} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
            <h3 className="text-sm font-bold text-navy-900 mb-2">{l.label}</h3>
            <ul className="list-disc list-inside space-y-1 text-sm text-slate-700">
              {(l.items || []).map((item, idx) => (
                <li key={idx}>{item}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  )
}
