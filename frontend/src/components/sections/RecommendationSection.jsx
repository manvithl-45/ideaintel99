import { Compass, CheckSquare } from 'lucide-react'

export default function RecommendationSection({ data }) {
  if (!data) return null
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border-2 border-navy-900/15 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-3">
          <Compass className="h-5 w-5 text-blue-600" />
          Final Recommendation
        </div>
        <p className="text-base font-semibold text-navy-900">{data.worth_exploring}</p>
        <p className="mt-2 text-sm text-slate-700 leading-relaxed">{data.balanced_verdict}</p>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="text-xs font-semibold uppercase text-emerald-600">Strongest Opportunity</div>
          <p className="mt-1.5 text-sm text-slate-700">{data.strongest_opportunity}</p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="text-xs font-semibold uppercase text-amber-600">Biggest Challenge</div>
          <p className="mt-1.5 text-sm text-slate-700">{data.biggest_challenge}</p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="text-xs font-semibold uppercase text-blue-600">Key Differentiator</div>
          <p className="mt-1.5 text-sm text-slate-700">{data.key_differentiator}</p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="text-xs font-semibold uppercase text-indigo-600">What to Develop First</div>
          <p className="mt-1.5 text-sm text-slate-700">{data.what_to_develop_first}</p>
        </div>
      </div>

      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-sm font-bold text-navy-900 mb-3">
          <CheckSquare className="h-4 w-4 text-blue-600" />
          Validate Before Investing
        </div>
        <ul className="space-y-2">
          {(data.validate_before_investing || []).map((item, i) => (
            <li key={i} className="flex items-start gap-2.5 text-sm text-slate-700">
              <span className="mt-1 h-2 w-2 rounded-full bg-blue-600 shrink-0" />
              <span>{item}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}
