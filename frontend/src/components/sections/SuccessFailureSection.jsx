import { Award, AlertTriangle, ExternalLink } from 'lucide-react'

export function SuccessSection({ data }) {
  if (!data) return null
  const cases = data.cases || []
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <Award className="h-5 w-5 text-emerald-600" />
          Success Analysis
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      {cases.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center text-sm text-slate-500">
          No independently verified success cases were identified in the available research.
        </div>
      ) : (
        cases.map((c, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="text-lg font-bold text-navy-900">{c.name}</h3>
              <span className="rounded-full bg-emerald-50 border border-emerald-200 px-3 py-1 text-xs font-semibold text-emerald-700">
                {c.evidence_classification}
              </span>
            </div>
            <p className="text-sm text-slate-700"><strong>What was implemented:</strong> {c.what_was_implemented}</p>
            <p className="text-sm text-slate-700"><strong>Problem solved:</strong> {c.problem_solved}</p>
            <p className="text-sm text-slate-700"><strong>Adopted by:</strong> {c.adopted_by}</p>
            <p className="text-xs text-slate-600 bg-slate-50 rounded-xl p-3">
              <strong>Supporting evidence:</strong> {c.supporting_evidence}
            </p>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div>
                <div className="text-xs font-semibold uppercase text-slate-500 mb-1">Success Factors</div>
                <ul className="list-disc list-inside text-xs text-slate-700 space-y-1">
                  {(c.success_factors || []).map((f, i) => <li key={i}>{f}</li>)}
                </ul>
              </div>
              <div>
                <div className="text-xs font-semibold uppercase text-slate-500 mb-1">Lessons Learned</div>
                <ul className="list-disc list-inside text-xs text-slate-700 space-y-1">
                  {(c.lessons_learned || []).map((l, i) => <li key={i}>{l}</li>)}
                </ul>
              </div>
            </div>
            {c.source_urls?.length > 0 && (
              <div className="pt-2 border-t border-slate-100 flex flex-wrap gap-3">
                {c.source_urls.map((u, i) => (
                  <a key={i} href={u} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1 text-xs text-blue-600 hover:underline">
                    Source {i + 1} <ExternalLink className="h-3 w-3" />
                  </a>
                ))}
              </div>
            )}
          </div>
        ))
      )}
    </div>
  )
}

export function FailureSection({ data }) {
  if (!data) return null
  const cases = data.cases || []
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <AlertTriangle className="h-5 w-5 text-amber-600" />
          Failure &amp; Challenge Analysis
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      {cases.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center text-sm text-slate-500">
          No reliable documented failure cases were identified in the available research.
        </div>
      ) : (
        cases.map((c, idx) => (
          <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-3">
            <h3 className="text-lg font-bold text-navy-900">{c.name}</h3>
            <p className="text-sm text-slate-700"><strong>Original Objective:</strong> {c.original_objective}</p>
            <p className="text-sm text-slate-700"><strong>What Went Wrong:</strong> {c.what_went_wrong}</p>

            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              <div className="rounded-xl bg-red-50/60 border border-red-100 p-3.5">
                <div className="text-xs font-semibold uppercase text-red-700 mb-1">Confirmed Causes</div>
                <ul className="list-disc list-inside text-xs text-slate-700 space-y-1">
                  {(c.confirmed_causes || []).length ? c.confirmed_causes.map((x, i) => <li key={i}>{x}</li>) : <li>None confirmed in available evidence.</li>}
                </ul>
              </div>
              <div className="rounded-xl bg-amber-50/60 border border-amber-100 p-3.5">
                <div className="text-xs font-semibold uppercase text-amber-800 mb-1">Possible Contributing Factors</div>
                <ul className="list-disc list-inside text-xs text-slate-700 space-y-1">
                  {(c.possible_contributing_factors || []).length ? c.possible_contributing_factors.map((x, i) => <li key={i}>{x}</li>) : <li>None noted.</li>}
                </ul>
              </div>
            </div>
          </div>
        ))
      )}
    </div>
  )
}
