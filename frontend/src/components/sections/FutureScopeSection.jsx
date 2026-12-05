import { Sparkles, Leaf } from 'lucide-react'

const HORIZON_STYLES = {
  'Realistic near-term opportunity': 'bg-emerald-50 text-emerald-700 border-emerald-200',
  'Medium-term possibility': 'bg-blue-50 text-blue-700 border-blue-200',
  'Speculative long-term scenario': 'bg-purple-50 text-purple-700 border-purple-200',
}

export default function FutureScopeSection({ data }) {
  if (!data) return null
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <Sparkles className="h-5 w-5 text-blue-600" />
          Future Scope Analysis
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        {(data.items || []).map((item, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm flex flex-col justify-between">
            <div>
              <div className="flex items-center justify-between gap-2 mb-2">
                <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                  {item.category}
                </span>
                <span
                  className={`rounded-full border px-2.5 py-0.5 text-[11px] font-semibold ${
                    HORIZON_STYLES[item.horizon] || 'bg-slate-100 text-slate-700'
                  }`}
                >
                  {item.horizon}
                </span>
              </div>
              <h3 className="text-base font-bold text-navy-900">{item.title}</h3>
              <p className="mt-2 text-sm text-slate-700 leading-relaxed">{item.description}</p>
            </div>
            {item.assumptions && (
              <p className="mt-3 rounded-lg bg-slate-50 p-2.5 text-xs text-slate-600">
                <strong>Assumptions:</strong> {item.assumptions}
              </p>
            )}
          </div>
        ))}
      </div>

      {data.social_environmental_impact && (
        <div className="rounded-2xl border border-emerald-200 bg-emerald-50/50 p-5">
          <div className="flex items-center gap-2 text-sm font-bold text-emerald-900 mb-1">
            <Leaf className="h-4 w-4 text-emerald-600" />
            Social &amp; Environmental Impact
          </div>
          <p className="text-sm text-emerald-800">{data.social_environmental_impact}</p>
        </div>
      )}
    </div>
  )
}
