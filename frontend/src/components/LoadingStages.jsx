import { CheckCircle2, Circle, Loader2, AlertCircle } from 'lucide-react'

const DEFAULT_STAGES = [
  { stage_number: 1, stage_name: 'Understanding your idea', status: 'in_progress' },
  { stage_number: 2, stage_name: 'Searching existing implementations', status: 'pending' },
  { stage_number: 3, stage_name: 'Analyzing success and failure cases', status: 'pending' },
  { stage_number: 4, stage_name: 'Identifying improvement opportunities', status: 'pending' },
  { stage_number: 5, stage_name: 'Estimating capital', status: 'pending' },
  { stage_number: 6, stage_name: 'Evaluating future scope', status: 'pending' },
  { stage_number: 7, stage_name: 'Preparing your report', status: 'pending' },
]

export default function LoadingStages({ stages = DEFAULT_STAGES, error = null }) {
  const list = stages && stages.length ? stages : DEFAULT_STAGES

  return (
    <div className="mx-auto max-w-2xl rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-sm">
      <div className="flex items-center gap-3 mb-6">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-50 text-blue-600">
          <Loader2 className="h-5 w-5 animate-spin" />
        </div>
        <div>
          <h2 className="text-lg font-bold text-navy-900">Researching &amp; Analyzing Your Idea</h2>
          <p className="text-sm text-slate-500">
            Stages mark complete only after each backend task finishes.
          </p>
        </div>
      </div>

      {error && (
        <div className="mb-5 flex items-start gap-2.5 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
          <AlertCircle className="h-5 w-5 shrink-0 mt-0.5" />
          <span>{error}</span>
        </div>
      )}

      <div className="space-y-3">
        {list.map((stage) => {
          const isDone = stage.status === 'completed'
          const isActive = stage.status === 'in_progress'
          const isFailed = stage.status === 'failed'

          return (
            <div
              key={stage.stage_number}
              className={`flex items-center justify-between rounded-xl border px-4 py-3 transition-colors ${
                isDone
                  ? 'border-emerald-200 bg-emerald-50/50'
                  : isActive
                  ? 'border-blue-200 bg-blue-50/60'
                  : isFailed
                  ? 'border-red-200 bg-red-50'
                  : 'border-slate-100 bg-slate-50/60'
              }`}
            >
              <div className="flex items-center gap-3">
                {isDone ? (
                  <CheckCircle2 className="h-5 w-5 text-emerald-600 shrink-0" />
                ) : isActive ? (
                  <Loader2 className="h-5 w-5 text-blue-600 animate-spin shrink-0" />
                ) : isFailed ? (
                  <AlertCircle className="h-5 w-5 text-red-600 shrink-0" />
                ) : (
                  <Circle className="h-5 w-5 text-slate-300 shrink-0" />
                )}
                <span
                  className={`text-sm font-medium ${
                    isDone
                      ? 'text-emerald-900'
                      : isActive
                      ? 'text-navy-900 font-semibold'
                      : 'text-slate-500'
                  }`}
                >
                  {stage.stage_number}. {stage.stage_name}
                </span>
              </div>

              <span className="text-xs font-medium uppercase tracking-wider text-slate-400">
                {isDone ? 'Done' : isActive ? 'Running' : isFailed ? 'Failed' : 'Queued'}
              </span>
            </div>
          )
        })}
      </div>
    </div>
  )
}
