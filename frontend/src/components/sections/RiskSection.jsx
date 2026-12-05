import { ShieldAlert } from 'lucide-react'

const LEVEL_STYLES = {
  Low: 'bg-emerald-50 text-emerald-700 border-emerald-200',
  Medium: 'bg-amber-50 text-amber-700 border-amber-200',
  High: 'bg-red-50 text-red-700 border-red-200',
}

export default function RiskSection({ data }) {
  if (!data) return null
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <ShieldAlert className="h-5 w-5 text-red-600" />
          Risk Analysis
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      <div className="space-y-4">
        {(data.risks || []).map((risk, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span className="text-xs font-bold uppercase tracking-wider text-navy-900">
                {risk.risk_type} Risk
              </span>
              <div className="flex items-center gap-2">
                <span className={`rounded-full border px-2.5 py-0.5 text-xs font-semibold ${LEVEL_STYLES[risk.likelihood]}`}>
                  Likelihood: {risk.likelihood}
                </span>
                <span className={`rounded-full border px-2.5 py-0.5 text-xs font-semibold ${LEVEL_STYLES[risk.potential_impact]}`}>
                  Impact: {risk.potential_impact}
                </span>
              </div>
            </div>
            <p className="text-sm text-slate-800 font-medium">{risk.description}</p>
            <p className="mt-2 rounded-xl bg-slate-50 p-3 text-xs text-slate-700">
              <strong className="text-slate-900">Mitigation Strategy:</strong> {risk.mitigation_strategy}
            </p>
          </div>
        ))}
      </div>
    </div>
  )
}
