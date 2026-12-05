import { Scale } from 'lucide-react'

export default function CompetitorSection({ data }) {
  if (!data) return null
  const competitors = data.competitors || []

  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <Scale className="h-5 w-5 text-blue-600" />
          Competitor Comparison
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary}</p>
      </div>

      {competitors.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center text-sm text-slate-500">
          No direct competitors were structured from the available research.
        </div>
      ) : (
        <div className="rounded-2xl border border-slate-200 bg-white shadow-sm overflow-x-auto">
          <table className="min-w-full divide-y divide-slate-200 text-sm">
            <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
              <tr>
                <th className="px-4 py-3.5">Competitor</th>
                <th className="px-4 py-3.5">Main Purpose</th>
                <th className="px-4 py-3.5">Target Users</th>
                <th className="px-4 py-3.5">Reach</th>
                <th className="px-4 py-3.5">Strengths</th>
                <th className="px-4 py-3.5">Limitations</th>
                <th className="px-4 py-3.5">Pricing</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 bg-white">
              {competitors.map((comp, idx) => (
                <tr key={idx} className="align-top hover:bg-slate-50/70">
                  <td className="px-4 py-3.5 font-semibold text-navy-900 whitespace-nowrap">{comp.name}</td>
                  <td className="px-4 py-3.5 text-slate-700 min-w-[160px]">{comp.main_purpose}</td>
                  <td className="px-4 py-3.5 text-slate-600 min-w-[140px]">{comp.target_users}</td>
                  <td className="px-4 py-3.5 text-slate-600 whitespace-nowrap">{comp.geographic_reach}</td>
                  <td className="px-4 py-3.5 text-slate-700 min-w-[160px]">
                    <ul className="list-disc list-inside text-xs space-y-1">
                      {(comp.strengths || []).map((s, i) => <li key={i}>{s}</li>)}
                    </ul>
                  </td>
                  <td className="px-4 py-3.5 text-slate-700 min-w-[160px]">
                    <ul className="list-disc list-inside text-xs space-y-1">
                      {(comp.limitations || []).map((l, i) => <li key={i}>{l}</li>)}
                    </ul>
                  </td>
                  <td className="px-4 py-3.5 text-xs text-slate-600 min-w-[130px]">{comp.pricing}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}
