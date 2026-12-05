import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, Clock, GitCompare, Search, Loader2 } from 'lucide-react'
import { getReportById, listHistory } from '../api/client'

export default function ExplorePage() {
  const [items, setItems] = useState([])
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(true)
  const [selectedIds, setSelectedIds] = useState([])
  const [compareReports, setCompareReports] = useState(null)

  async function fetchHistory(q = '') {
    setLoading(true)
    try {
      const data = await listHistory(q)
      setItems(data)
    } catch {
      setItems([])
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchHistory()
  }, [])

  function toggleSelect(id) {
    setCompareReports(null)
    setSelectedIds((prev) => {
      if (prev.includes(id)) return prev.filter((x) => x !== id)
      if (prev.length >= 2) return [prev[1], id]
      return [...prev, id]
    })
  }

  async function handleCompare() {
    if (selectedIds.length !== 2) return
    const [a, b] = await Promise.all([
      getReportById(selectedIds[0]),
      getReportById(selectedIds[1]),
    ])
    setCompareReports([a, b])
  }

  return (
    <div className="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between mb-8">
        <div>
          <h1 className="text-3xl font-extrabold text-navy-900">Explore Past Analyses</h1>
          <p className="mt-1 text-sm text-slate-600">
            Search previously analyzed ideas or select two reports to compare side-by-side.
          </p>
        </div>

        <div className="flex items-center gap-2">
          {selectedIds.length === 2 && (
            <button
              onClick={handleCompare}
              className="inline-flex items-center gap-1.5 rounded-xl bg-blue-600 px-4 py-2.5 text-xs font-semibold text-white hover:bg-blue-700"
            >
              <GitCompare className="h-4 w-4" />
              Compare Selected (2)
            </button>
          )}
          <Link
            to="/submit"
            className="inline-flex items-center gap-1.5 rounded-xl bg-navy-900 px-4 py-2.5 text-xs font-semibold text-white hover:bg-blue-600"
          >
            New Analysis
          </Link>
        </div>
      </div>

      <form
        onSubmit={(e) => {
          e.preventDefault()
          fetchHistory(query)
        }}
        className="mb-6 flex gap-2"
      >
        <div className="relative flex-1">
          <Search className="absolute left-3.5 top-3 h-4 w-4 text-slate-400" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search by idea name, description, or domain..."
            className="w-full rounded-xl border border-slate-300 bg-white pl-10 pr-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
          />
        </div>
        <button
          type="submit"
          className="rounded-xl border border-slate-200 bg-white px-5 py-2.5 text-sm font-semibold text-navy-900 hover:bg-slate-50"
        >
          Search
        </button>
      </form>

      {compareReports && (
        <div className="mb-8 rounded-2xl border-2 border-blue-200 bg-white p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-bold text-navy-900">Side-by-Side Idea Comparison</h2>
            <button
              onClick={() => setCompareReports(null)}
              className="text-xs font-semibold text-slate-500 hover:text-navy-900"
            >
              Close
            </button>
          </div>
          <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
            {compareReports.map((rep) => (
              <div key={rep.id} className="rounded-xl border border-slate-200 bg-slate-50/70 p-4 space-y-2 text-sm">
                <div className="text-xs font-semibold text-blue-600">
                  {rep.domain} • {rep.location} • {rep.development_scale}
                </div>
                <div className="text-base font-bold text-navy-900">{rep.overview?.idea_title}</div>
                <p className="text-xs text-slate-700">{rep.overview?.summary}</p>
                <div className="pt-2 border-t border-slate-200 text-xs">
                  <strong>Expected Initial Capital:</strong>{' '}
                  {rep.capital_estimation?.currency_symbol}
                  {Number(rep.capital_estimation?.total_initial_capital_expected || 0).toLocaleString()}
                </div>
                <div className="text-xs">
                  <strong>Existing Implementations Found:</strong>{' '}
                  {rep.existing_implementations?.implementations?.length || 0}
                </div>
                <div className="text-xs">
                  <strong>Verdict:</strong> {rep.final_recommendation?.worth_exploring}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {loading ? (
        <div className="flex py-16 justify-center">
          <Loader2 className="h-7 w-7 animate-spin text-blue-600" />
        </div>
      ) : items.length === 0 ? (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-white p-12 text-center">
          <p className="text-sm text-slate-500">No saved reports found yet. Submit an idea to generate your first report.</p>
          <Link
            to="/submit"
            className="mt-4 inline-flex items-center gap-1.5 rounded-xl bg-navy-900 px-5 py-2.5 text-sm font-semibold text-white"
          >
            Analyze an Idea <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {items.map((item) => {
            const isSelected = selectedIds.includes(item.id)
            return (
              <div
                key={item.id}
                className={`rounded-2xl border bg-white p-5 shadow-sm transition-all ${
                  isSelected ? 'border-blue-500 ring-2 ring-blue-500/20' : 'border-slate-200'
                }`}
              >
                <div className="flex items-start justify-between gap-2">
                  <div className="text-xs font-semibold text-blue-600">
                    {item.domain} • {item.location}
                  </div>
                  <label className="inline-flex items-center gap-1.5 text-xs text-slate-500 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => toggleSelect(item.id)}
                      className="rounded border-slate-300 text-blue-600"
                    />
                    Compare
                  </label>
                </div>

                <h3 className="mt-1.5 text-base font-bold text-navy-900">
                  {item.idea_name || 'Untitled Concept'}
                </h3>
                <p className="mt-1.5 text-sm text-slate-600 line-clamp-2">{item.idea_description}</p>

                <div className="mt-4 flex items-center justify-between pt-3 border-t border-slate-100">
                  <span className="inline-flex items-center gap-1 text-xs text-slate-400">
                    <Clock className="h-3.5 w-3.5" />
                    {item.created_at ? new Date(item.created_at).toLocaleDateString() : 'Recent'}
                  </span>
                  <Link
                    to={`/report/${item.id}`}
                    className="inline-flex items-center gap-1 text-xs font-semibold text-navy-900 hover:text-blue-600"
                  >
                    View Report <ArrowRight className="h-3.5 w-3.5" />
                  </Link>
                </div>
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}
