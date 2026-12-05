import { ExternalLink, Globe, Layers } from 'lucide-react'

const BADGE_STYLES = {
  'Directly similar implementation': 'bg-indigo-50 text-indigo-700 border-indigo-200',
  'Partially similar implementation': 'bg-blue-50 text-blue-700 border-blue-200',
  'Related technology or alternative solution': 'bg-amber-50 text-amber-700 border-amber-200',
  'Research or experimental prototype': 'bg-purple-50 text-purple-700 border-purple-200',
}

export default function ImplementationsSection({ data }) {
  if (!data) return null
  const items = data.implementations || []

  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <Layers className="h-5 w-5 text-blue-600" />
          Existing Implementations Summary
        </div>
        <p className="text-sm text-slate-700 leading-relaxed">{data.summary_note}</p>
      </div>

      {items.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center text-sm text-slate-500">
          No sufficiently similar implementation was identified in the available research.
        </div>
      ) : (
        <div className="space-y-4">
          {items.map((item, idx) => (
            <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div>
                  <h3 className="text-lg font-bold text-navy-900">{item.name}</h3>
                  <div className="mt-1 flex flex-wrap items-center gap-3 text-xs text-slate-500">
                    {item.country_or_region && (
                      <span className="inline-flex items-center gap-1">
                        <Globe className="h-3.5 w-3.5" />
                        {item.country_or_region}
                      </span>
                    )}
                    <span>Status: {item.operational_status}</span>
                  </div>
                </div>
                <span
                  className={`rounded-full border px-3 py-1 text-xs font-semibold ${
                    BADGE_STYLES[item.classification] || 'bg-slate-100 text-slate-700 border-slate-200'
                  }`}
                >
                  {item.classification}
                </span>
              </div>

              <p className="mt-3 text-sm text-slate-700 leading-relaxed">{item.description}</p>
              <p className="mt-2 text-xs text-slate-600">
                <strong className="text-slate-800">How it works:</strong> {item.how_it_works}
              </p>

              <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
                <div className="rounded-xl bg-slate-50 p-3.5">
                  <div className="text-xs font-semibold uppercase tracking-wider text-slate-500 mb-1.5">
                    Similarities
                  </div>
                  <ul className="list-disc list-inside space-y-1 text-xs text-slate-700">
                    {(item.similarities || []).map((s, i) => (
                      <li key={i}>{s}</li>
                    ))}
                  </ul>
                </div>
                <div className="rounded-xl bg-slate-50 p-3.5">
                  <div className="text-xs font-semibold uppercase tracking-wider text-slate-500 mb-1.5">
                    Differences
                  </div>
                  <ul className="list-disc list-inside space-y-1 text-xs text-slate-700">
                    {(item.differences || []).map((d, i) => (
                      <li key={i}>{d}</li>
                    ))}
                  </ul>
                </div>
              </div>

              {(item.website_url || (item.source_urls && item.source_urls.length > 0)) && (
                <div className="mt-4 flex flex-wrap items-center gap-3 pt-3 border-t border-slate-100">
                  {item.website_url && (
                    <a
                      href={item.website_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs font-semibold text-blue-600 hover:underline"
                    >
                      Visit Website <ExternalLink className="h-3 w-3" />
                    </a>
                  )}
                  {(item.source_urls || []).map((u, i) => (
                    <a
                      key={i}
                      href={u}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-xs text-slate-500 hover:text-blue-600 hover:underline"
                    >
                      Source {i + 1} <ExternalLink className="h-3 w-3" />
                    </a>
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
