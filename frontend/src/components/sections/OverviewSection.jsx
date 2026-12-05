import { Target, CheckCircle2, Info } from 'lucide-react'

export default function OverviewSection({ data }) {
  if (!data) return null
  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
          <span className="inline-flex items-center gap-1.5 rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">
            {data.domain}
          </span>
          <span className="inline-flex items-center gap-1 text-xs text-slate-500">
            <Info className="h-3.5 w-3.5" />
            {data.epistemic_note}
          </span>
        </div>
        <h2 className="text-2xl font-bold text-navy-900">{data.idea_title}</h2>
        <p className="mt-3 text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h3 className="text-sm font-semibold uppercase tracking-wider text-slate-500">
            Problem Being Addressed
          </h3>
          <p className="mt-2.5 text-sm text-slate-700 leading-relaxed">{data.problem_addressed}</p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h3 className="text-sm font-semibold uppercase tracking-wider text-slate-500">
            Proposed Solution
          </h3>
          <p className="mt-2.5 text-sm text-slate-700 leading-relaxed">{data.proposed_solution}</p>
        </div>
      </div>

      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-semibold mb-2">
          <Target className="h-4 w-4 text-blue-600" />
          Target Audience
        </div>
        <p className="text-sm text-slate-700">{data.target_audience}</p>
      </div>

      <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h3 className="text-sm font-semibold text-navy-900 mb-3">Main Objectives</h3>
          <ul className="space-y-2">
            {(data.main_objectives || []).map((obj, idx) => (
              <li key={idx} className="flex items-start gap-2 text-sm text-slate-700">
                <CheckCircle2 className="h-4 w-4 text-blue-600 shrink-0 mt-0.5" />
                <span>{obj}</span>
              </li>
            ))}
          </ul>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h3 className="text-sm font-semibold text-navy-900 mb-3">Expected Benefits</h3>
          <ul className="space-y-2">
            {(data.expected_benefits || []).map((ben, idx) => (
              <li key={idx} className="flex items-start gap-2 text-sm text-slate-700">
                <CheckCircle2 className="h-4 w-4 text-emerald-600 shrink-0 mt-0.5" />
                <span>{ben}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  )
}
