import { Cpu } from 'lucide-react'

export default function TechStackSection({ data }) {
  if (!data) return null
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <Cpu className="h-5 w-5 text-blue-600" />
          Recommended Technology Stack
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        {(data.recommendations || []).map((rec, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
            <div className="text-xs font-semibold uppercase tracking-wider text-blue-600">{rec.layer}</div>
            <h3 className="mt-1 text-base font-bold text-navy-900">{rec.recommended_tech}</h3>
            <p className="mt-2 text-sm text-slate-700">{rec.suitability_reason}</p>
            {rec.alternatives?.length > 0 && (
              <div className="mt-3 text-xs text-slate-500">
                <strong>Alternatives:</strong> {rec.alternatives.join(', ')}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
