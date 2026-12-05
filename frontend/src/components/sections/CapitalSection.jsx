import { DollarSign, Info } from 'lucide-react'
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts'

function fmt(amount, symbol) {
  if (amount == null) return '-'
  return `${symbol}${Number(amount).toLocaleString()}`
}

export default function CapitalSection({ data }) {
  if (!data) return null
  const sym = data.currency_symbol || '$'

  const chartData = (data.phase_estimates || []).map((p) => ({
    name: p.phase_name.replace(/^\d+\.\s*/, ''),
    Minimum: p.minimum,
    Expected: p.expected,
    'Higher Budget': p.higher_budget,
  }))

  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
          <div className="flex items-center gap-2 text-navy-900 font-bold text-lg">
            <DollarSign className="h-5 w-5 text-blue-600" />
            Capital Estimation Engine ({data.currency})
          </div>
          <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">
            Confidence: {data.confidence_level} • {data.location}
          </span>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div className="rounded-xl border border-slate-200 bg-slate-50 p-4">
            <div className="text-xs font-medium text-slate-500">Initial Capital (Minimum)</div>
            <div className="mt-1 text-2xl font-extrabold text-navy-900">
              {fmt(data.total_initial_capital_minimum, sym)}
            </div>
            <div className="mt-1 text-xs text-slate-500">MVP + Initial Launch</div>
          </div>
          <div className="rounded-xl border-2 border-blue-200 bg-blue-50/50 p-4">
            <div className="text-xs font-semibold text-blue-700">Initial Capital (Expected)</div>
            <div className="mt-1 text-2xl font-extrabold text-blue-700">
              {fmt(data.total_initial_capital_expected, sym)}
            </div>
            <div className="mt-1 text-xs text-blue-600">Recommended planning baseline</div>
          </div>
          <div className="rounded-xl border border-slate-200 bg-slate-50 p-4">
            <div className="text-xs font-medium text-slate-500">Monthly Operational (OpEx)</div>
            <div className="mt-1 text-2xl font-extrabold text-navy-900">
              {fmt(data.monthly_operational_cost?.expected, sym)}/mo
            </div>
            <div className="mt-1 text-xs text-slate-500">
              Range: {fmt(data.monthly_operational_cost?.minimum, sym)} – {fmt(data.monthly_operational_cost?.higher_budget, sym)}
            </div>
          </div>
        </div>
      </div>

      {chartData.length > 0 && (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <h3 className="text-sm font-bold text-navy-900 mb-4">Phase-by-Phase Capital Comparison ({data.currency})</h3>
          <div className="h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData} margin={{ top: 10, right: 16, left: 8, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="name" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 12 }} />
                <Tooltip formatter={(v) => fmt(v, sym)} />
                <Legend />
                <Bar dataKey="Minimum" fill="#94a3b8" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Expected" fill="#2563eb" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Higher Budget" fill="#0B132B" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      <div className="rounded-2xl border border-slate-200 bg-white shadow-sm overflow-x-auto">
        <div className="px-6 py-4 border-b border-slate-100">
          <h3 className="text-sm font-bold text-navy-900">MVP Cost Breakdown</h3>
        </div>
        <table className="min-w-full divide-y divide-slate-200 text-sm">
          <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
            <tr>
              <th className="px-4 py-3">Category</th>
              <th className="px-4 py-3">Minimum</th>
              <th className="px-4 py-3">Expected</th>
              <th className="px-4 py-3">Higher Budget</th>
              <th className="px-4 py-3">Basis</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {(data.cost_breakdown || []).map((item, idx) => (
              <tr key={idx} className="hover:bg-slate-50/70">
                <td className="px-4 py-3">
                  <div className="font-semibold text-navy-900">{item.category}</div>
                  <div className="text-xs text-slate-500">{item.description}</div>
                </td>
                <td className="px-4 py-3 whitespace-nowrap">{fmt(item.minimum, sym)}</td>
                <td className="px-4 py-3 font-semibold text-blue-700 whitespace-nowrap">{fmt(item.expected, sym)}</td>
                <td className="px-4 py-3 whitespace-nowrap">{fmt(item.higher_budget, sym)}</td>
                <td className="px-4 py-3 text-xs text-slate-500 whitespace-nowrap">{item.basis}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="grid grid-cols-1 gap-5 md:grid-cols-2">
        <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <h3 className="text-sm font-bold text-navy-900 mb-2">Key Assumptions</h3>
          <ul className="list-disc list-inside space-y-1.5 text-xs text-slate-700">
            {(data.assumptions || []).map((a, i) => <li key={i}>{a}</li>)}
          </ul>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <h3 className="text-sm font-bold text-navy-900 mb-2">Excluded Costs</h3>
          <ul className="list-disc list-inside space-y-1.5 text-xs text-slate-700">
            {(data.excluded_costs || []).map((e, i) => <li key={i}>{e}</li>)}
          </ul>
        </div>
      </div>

      <div className="flex items-start gap-2 rounded-xl bg-amber-50 border border-amber-200 p-3.5 text-xs text-amber-800">
        <Info className="h-4 w-4 shrink-0 mt-0.5" />
        <span>{data.disclaimer}</span>
      </div>
    </div>
  )
}
