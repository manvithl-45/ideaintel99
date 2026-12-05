import { BookOpen, ExternalLink } from 'lucide-react'

export default function SourcesSection({ sources = [] }) {
  return (
    <div className="space-y-5">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center gap-2 text-navy-900 font-bold text-lg mb-2">
          <BookOpen className="h-5 w-5 text-blue-600" />
          Sources &amp; References
        </div>
        <p className="text-sm text-slate-600">
          External sources retrieved and referenced during research. Claims without external URLs
          are labelled as AI-generated interpretations or programmatic estimates.
        </p>
      </div>

      {sources.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center text-sm text-slate-500">
          No external web sources were retrieved for this report.
        </div>
      ) : (
        <div className="space-y-3">
          {sources.map((src, idx) => (
            <div key={idx} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h3 className="text-sm font-bold text-navy-900">{src.title}</h3>
                <div className="mt-1 flex flex-wrap items-center gap-3 text-xs text-slate-500">
                  <span>Publisher: {src.publisher}</span>
                  {src.publication_date && <span>Published: {src.publication_date}</span>}
                  <span>Accessed: {src.date_accessed}</span>
                </div>
                <div className="mt-1 text-xs text-blue-700 font-medium">
                  Supports: {src.section_supported}
                </div>
              </div>
              <a
                href={src.url}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 px-3.5 py-2 text-xs font-semibold text-navy-900 hover:bg-slate-50 shrink-0"
              >
                Open Source <ExternalLink className="h-3.5 w-3.5" />
              </a>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
