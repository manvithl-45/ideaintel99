import { Lightbulb } from 'lucide-react'

const DIFFICULTY_STYLES = {
  Low: 'bg-emerald-50 text-emerald-700 border-emerald-200',
  Medium: 'bg-amber-50 text-amber-700 border-amber-200',
  High: 'bg-red-50 text-red-700 border-red-200',
}

export default function ImprovementsSection({ data }) {
  if (!data) return null
  const list = data.opportunities || []

  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <Lightbulb className="h-5 w-5 text-blue-600" />
          Improvement Opportunities
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      <div className="grid grid-cols-1 gap-4">
        {list.map((item, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
            <div className="flex flex-wrap items-start justify-between gap-2 mb-3">
              <div>
                <span className="text-xs font-semibold uppercase tracking-wider text-blue-600">
                  {item.category}
                </span>
                <h3 className="text-base font-bold text-navy-900 mt-0.5">{item.title}</h3>
              </div>
              <span
                className={`rounded-full border px-3 py-1 text-xs font-semibold ${
                  DIFFICULTY_STYLES[item.implementation_difficulty] || 'bg-slate-100 text-slate-700'
                }`}
              >
                Difficulty: {item.implementation_difficulty}
              </span>
            </div>

            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 text-sm text-slate-700">
              <div>
                <strong className="text-slate-900">What to change:</strong> {item.what_to_change}
              </div>
              <div>
                <strong className="text-slate-900">Why useful:</strong> {item.why_useful}
              </div>
              <div>
                <strong className="text-slate-900">Problem solved:</strong> {item.problem_solved}
              </div>
              <div>
                <strong className="text-slate-900">Resources needed:</strong> {item.additional_resources_needed}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
