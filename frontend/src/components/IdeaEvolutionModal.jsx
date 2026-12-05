import { useState } from 'react'
import { GitCompare, Loader2, X, ArrowRight } from 'lucide-react'
import { evolveIdea } from '../api/client'

export default function IdeaEvolutionModal({ report, onClose, onApplyUpdatedReport }) {
  const [modifiedDesc, setModifiedDesc] = useState(report.idea_description)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [comparison, setComparison] = useState(null)

  async function handleEvolve(e) {
    e.preventDefault()
    if (modifiedDesc.trim().length < 10) {
      setError('Please enter at least 10 characters describing the modified idea.')
      return
    }
    setLoading(true)
    setError(null)
    try {
      const res = await evolveIdea({
        original_analysis_id: report.id,
        original_idea_description: report.idea_description,
        modified_idea_description: modifiedDesc.trim(),
        idea_name: report.idea_name,
        domain: report.domain,
        location: report.location,
        development_scale: report.development_scale,
      })
      setComparison(res)
    } catch (err) {
      setError(err?.response?.data?.detail || 'Failed to evolve idea. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-navy-900/60 backdrop-blur-sm p-4">
      <div className="max-h-[90vh] w-full max-w-3xl overflow-y-auto rounded-2xl bg-white p-6 shadow-xl">
        <div className="flex items-center justify-between border-b border-slate-100 pb-4">
          <div className="flex items-center gap-2">
            <GitCompare className="h-5 w-5 text-blue-600" />
            <h2 className="text-lg font-bold text-navy-900">Idea Evolution Engine</h2>
          </div>
          <button onClick={onClose} className="rounded-lg p-1.5 text-slate-400 hover:bg-slate-100">
            <X className="h-5 w-5" />
          </button>
        </div>

        {!comparison ? (
          <form onSubmit={handleEvolve} className="mt-4 space-y-4">
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-500 mb-1">
                Original Idea
              </label>
              <div className="rounded-xl bg-slate-50 p-3 text-sm text-slate-600">
                {report.idea_description}
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700 mb-1">
                Modified Idea Description
              </label>
              <textarea
                rows={4}
                value={modifiedDesc}
                onChange={(e) => setModifiedDesc(e.target.value)}
                placeholder="e.g., An offline-first medical record platform for rural healthcare clinics..."
                className="w-full rounded-xl border border-slate-300 p-3 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20"
              />
            </div>

            {error && <p className="text-sm text-red-600">{error}</p>}

            <div className="flex justify-end gap-3 pt-2">
              <button
                type="button"
                onClick={onClose}
                className="rounded-xl border border-slate-200 px-4 py-2 text-sm font-medium text-slate-700 hover:bg-slate-50"
              >
                Cancel
              </button>
              <button
                type="submit"
                disabled={loading}
                className="inline-flex items-center gap-2 rounded-xl bg-navy-900 px-5 py-2 text-sm font-semibold text-white hover:bg-blue-600 disabled:opacity-60"
              >
                {loading && <Loader2 className="h-4 w-4 animate-spin" />}
                {loading ? 'Re-evaluating...' : 'Compare & Re-Analyze'}
              </button>
            </div>
          </form>
        ) : (
          <div className="mt-4 space-y-4">
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
              <div className="rounded-xl bg-slate-50 p-3.5 text-xs">
                <div className="font-semibold uppercase text-slate-400 mb-1">Before</div>
                <p className="text-slate-700">{comparison.original_idea}</p>
              </div>
              <div className="rounded-xl bg-blue-50/70 border border-blue-200 p-3.5 text-xs">
                <div className="font-semibold uppercase text-blue-700 mb-1">After</div>
                <p className="text-navy-900 font-medium">{comparison.modified_idea}</p>
              </div>
            </div>

            <div className="rounded-xl border border-slate-200 p-4 text-sm space-y-2">
              <div className="font-bold text-navy-900">Objective Assessment</div>
              <p className="text-slate-700">{comparison.innovation_assessment}</p>
              <p className="text-xs font-semibold text-blue-700">{comparison.capital_delta_summary}</p>
            </div>

            <div className="grid grid-cols-1 gap-4 sm:grid-cols-3 text-xs">
              <div className="rounded-xl bg-slate-50 p-3.5">
                <div className="font-bold text-navy-900 mb-1.5">Key Changes</div>
                <ul className="list-disc list-inside space-y-1 text-slate-700">
                  {comparison.key_changes_identified.map((c, i) => <li key={i}>{c}</li>)}
                </ul>
              </div>
              <div className="rounded-xl bg-emerald-50/60 p-3.5">
                <div className="font-bold text-emerald-900 mb-1.5">New Opportunities</div>
                <ul className="list-disc list-inside space-y-1 text-emerald-800">
                  {comparison.new_opportunities.map((o, i) => <li key={i}>{o}</li>)}
                </ul>
              </div>
              <div className="rounded-xl bg-amber-50/60 p-3.5">
                <div className="font-bold text-amber-900 mb-1.5">New Challenges</div>
                <ul className="list-disc list-inside space-y-1 text-amber-800">
                  {comparison.new_challenges.map((c, i) => <li key={i}>{c}</li>)}
                </ul>
              </div>
            </div>

            <div className="flex justify-end gap-3 pt-2">
              <button
                type="button"
                onClick={() => setComparison(null)}
                className="rounded-xl border border-slate-200 px-4 py-2 text-sm font-medium text-slate-700"
              >
                Edit Again
              </button>
              <button
                type="button"
                onClick={() => onApplyUpdatedReport(comparison.updated_report)}
                className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-2 text-sm font-semibold text-white hover:bg-blue-700"
              >
                Open Updated Report <ArrowRight className="h-4 w-4" />
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
