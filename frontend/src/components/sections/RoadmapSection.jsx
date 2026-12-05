import { Map } from 'lucide-react'

export default function RoadmapSection({ data }) {
  if (!data) return null
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2 text-navy-900 font-bold text-lg">
            <Map className="h-5 w-5 text-blue-600" />
            Implementation Roadmap
          </div>
          <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">
            Scale: {data.adapted_for_scale}
          </span>
        </div>
      </div>

      <div className="space-y-4">
        {(data.phases || []).map((phase) => (
          <div key={phase.phase_number} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
              <div className="flex items-center gap-3">
                <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-navy-900 text-xs font-bold text-white">
                  P{phase.phase_number}
                </span>
                <h3 className="text-base font-bold text-navy-900">{phase.phase_name}</h3>
              </div>
              <span className="rounded-lg bg-slate-100 px-3 py-1 text-xs font-semibold text-slate-700">
                Duration: {phase.estimated_duration}
              </span>
            </div>

            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4 text-xs">
              <div>
                <div className="font-semibold uppercase text-slate-400 mb-1">Activities</div>
                <ul className="list-disc list-inside space-y-1 text-slate-700">
                  {(phase.main_activities || []).map((a, i) => <li key={i}>{a}</li>)}
                </ul>
              </div>
              <div>
                <div className="font-semibold uppercase text-slate-400 mb-1">Resources</div>
                <ul className="list-disc list-inside space-y-1 text-slate-700">
                  {(phase.required_resources || []).map((r, i) => <li key={i}>{r}</li>)}
                </ul>
              </div>
              <div>
                <div className="font-semibold uppercase text-slate-400 mb-1">Deliverables</div>
                <ul className="list-disc list-inside space-y-1 text-slate-700">
                  {(phase.expected_deliverables || []).map((d, i) => <li key={i}>{d}</li>)}
                </ul>
              </div>
              <div>
                <div className="font-semibold uppercase text-slate-400 mb-1">Dependencies</div>
                <ul className="list-disc list-inside space-y-1 text-slate-700">
                  {(phase.dependencies || []).length ? phase.dependencies.map((d, i) => <li key={i}>{d}</li>) : <li>None</li>}
                </ul>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
