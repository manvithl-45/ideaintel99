import { useEffect, useState } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import { AlertCircle, ArrowRight, Sparkles } from 'lucide-react'
import { getAnalysisJobStatus, startAnalysisJob } from '../api/client'
import LoadingStages from '../components/LoadingStages'

const DOMAINS = [
  'Healthcare',
  'Connectivity',
  'Sustainability',
  'Education',
  'Agriculture',
  'Artificial Intelligence',
  'Transportation',
  'Finance',
  'Smart Cities',
  'Other',
]

const SCALES = [
  'College Project / Prototype',
  'Minimum Viable Product (MVP)',
  'Startup / Commercial Product',
  'Large-Scale Enterprise Solution',
]

const SAMPLE_PRESETS = [
  {
    label: 'Test Case 1: Healthcare',
    idea_name: 'MedBridge Record Exchange',
    idea_description: 'An online platform that allows hospitals to share patient medical records securely.',
    domain: 'Healthcare',
    location: 'India',
    development_scale: 'Minimum Viable Product (MVP)',
  },
  {
    label: 'Test Case 2: Sustainability',
    idea_name: 'SmartBin Route IoT',
    idea_description:
      'An IoT-based smart waste collection system that detects garbage-bin fill levels and optimizes collection routes.',
    domain: 'Sustainability',
    location: 'Global',
    development_scale: 'Startup / Commercial Product',
  },
  {
    label: 'Test Case 3: Connectivity',
    idea_name: 'ResilientMesh SOS',
    idea_description:
      'An offline communication network that allows people to exchange messages during natural disasters when internet connectivity is unavailable.',
    domain: 'Connectivity',
    location: 'India',
    development_scale: 'Minimum Viable Product (MVP)',
  },
]

export default function SubmitIdeaPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const prefill = location.state || {}

  const [ideaName, setIdeaName] = useState(prefill.idea_name || '')
  const [ideaDescription, setIdeaDescription] = useState(prefill.idea_description || '')
  const [problemSolved, setProblemSolved] = useState('')
  const [targetAudience, setTargetAudience] = useState('')
  const [domain, setDomain] = useState(prefill.domain || 'Healthcare')
  const [marketPreset, setMarketPreset] = useState('India')
  const [customMarket, setCustomMarket] = useState('')
  const [scale, setScale] = useState('Minimum Viable Product (MVP)')

  const [submitting, setSubmitting] = useState(false)
  const [jobStatus, setJobStatus] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    if (!jobStatus || jobStatus.status !== 'running') return
    const timer = setInterval(async () => {
      try {
        const updated = await getAnalysisJobStatus(jobStatus.job_id)
        setJobStatus(updated)
        if (updated.status === 'completed' && updated.analysis_id) {
          clearInterval(timer)
          navigate(`/report/${updated.analysis_id}`)
        } else if (updated.status === 'failed') {
          clearInterval(timer)
          setError(updated.error || 'Analysis failed. Please try again.')
          setSubmitting(false)
        }
      } catch {
        clearInterval(timer)
        setError('Lost connection while checking analysis progress. Please retry.')
        setSubmitting(false)
      }
    }, 650)
    return () => clearInterval(timer)
  }, [jobStatus, navigate])

  async function handleSubmit(e) {
    e.preventDefault()
    if (submitting) return
    if (ideaDescription.trim().length < 10) {
      setError('Please provide a detailed idea description (at least 10 characters).')
      return
    }
    const finalLocation =
      marketPreset === 'Other' ? customMarket.trim() || 'Global' : marketPreset

    setSubmitting(true)
    setError(null)
    try {
      const job = await startAnalysisJob({
        idea_name: ideaName.trim() || null,
        idea_description: ideaDescription.trim(),
        problem_being_solved: problemSolved.trim() || null,
        target_audience: targetAudience.trim() || null,
        domain,
        location: finalLocation,
        development_scale: scale,
      })
      setJobStatus(job)
    } catch (err) {
      setError(
        err?.response?.data?.detail ||
          'Unable to reach the IDEAINTEL backend. Make sure the FastAPI server is running.'
      )
      setSubmitting(false)
    }
  }

  function applyPreset(preset) {
    setIdeaName(preset.idea_name)
    setIdeaDescription(preset.idea_description)
    setDomain(preset.domain)
    setMarketPreset(preset.location)
    setScale(preset.development_scale)
    setError(null)
  }

  if (submitting && jobStatus) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-14 sm:px-6">
        <LoadingStages stages={jobStatus.stages} error={error} />
      </div>
    )
  }

  return (
    <div className="mx-auto max-w-4xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="mb-8">
        <h1 className="text-3xl font-extrabold text-navy-900">Submit Your Idea for Analysis</h1>
        <p className="mt-2 text-sm text-slate-600">
          Only the idea description is mandatory. Additional context helps tailor research,
          competitors, and capital estimation.
        </p>
        <div className="mt-4 flex flex-wrap gap-2">
          {SAMPLE_PRESETS.map((p) => (
            <button
              key={p.label}
              type="button"
              onClick={() => applyPreset(p)}
              className="rounded-full border border-slate-200 bg-white px-3.5 py-1.5 text-xs font-medium text-slate-700 hover:border-blue-300 hover:bg-blue-50 hover:text-blue-700 transition-colors"
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      {error && (
        <div className="mb-6 flex items-start gap-2.5 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
          <AlertCircle className="h-5 w-5 shrink-0 mt-0.5" />
          <span>{error}</span>
        </div>
      )}

      <form
        onSubmit={handleSubmit}
        className="space-y-6 rounded-2xl border border-slate-200 bg-white p-6 sm:p-8 shadow-sm"
      >
        <div>
          <label className="block text-sm font-semibold text-navy-900 mb-1.5">
            Idea Name <span className="text-slate-400 font-normal">(optional)</span>
          </label>
          <input
            type="text"
            value={ideaName}
            onChange={(e) => setIdeaName(e.target.value)}
            placeholder="e.g., MedBridge Exchange"
            className="w-full rounded-xl border border-slate-300 px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20"
          />
        </div>

        <div>
          <label className="block text-sm font-semibold text-navy-900 mb-1.5">
            Detailed Idea Description <span className="text-red-500">*</span>
          </label>
          <textarea
            required
            rows={4}
            value={ideaDescription}
            onChange={(e) => setIdeaDescription(e.target.value)}
            placeholder="Describe what your product or system does, how it works, and who benefits..."
            className="w-full rounded-xl border border-slate-300 px-4 py-3 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20"
          />
        </div>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2">
          <div>
            <label className="block text-sm font-semibold text-navy-900 mb-1.5">
              Problem Being Solved <span className="text-slate-400 font-normal">(optional)</span>
            </label>
            <textarea
              rows={3}
              value={problemSolved}
              onChange={(e) => setProblemSolved(e.target.value)}
              placeholder="What specific pain point or inefficiency does this address?"
              className="w-full rounded-xl border border-slate-300 px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20"
            />
          </div>
          <div>
            <label className="block text-sm font-semibold text-navy-900 mb-1.5">
              Target Audience <span className="text-slate-400 font-normal">(optional)</span>
            </label>
            <textarea
              rows={3}
              value={targetAudience}
              onChange={(e) => setTargetAudience(e.target.value)}
              placeholder="e.g., Rural clinics, municipalities, small businesses..."
              className="w-full rounded-xl border border-slate-300 px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20"
            />
          </div>
        </div>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-3">
          <div>
            <label className="block text-sm font-semibold text-navy-900 mb-1.5">
              Domain or Industry
            </label>
            <select
              value={domain}
              onChange={(e) => setDomain(e.target.value)}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
            >
              {DOMAINS.map((d) => (
                <option key={d} value={d}>{d}</option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-semibold text-navy-900 mb-1.5">
              Intended Geographic Market
            </label>
            <select
              value={marketPreset}
              onChange={(e) => setMarketPreset(e.target.value)}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
            >
              <option value="India">India (INR)</option>
              <option value="Global">Global (USD)</option>
              <option value="United States">United States (USD)</option>
              <option value="Europe">Europe (EUR)</option>
              <option value="United Kingdom">United Kingdom (GBP)</option>
              <option value="Other">Other specified region</option>
            </select>
            {marketPreset === 'Other' && (
              <input
                type="text"
                value={customMarket}
                onChange={(e) => setCustomMarket(e.target.value)}
                placeholder="Specify country or region..."
                className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-2 text-sm"
              />
            )}
          </div>

          <div>
            <label className="block text-sm font-semibold text-navy-900 mb-1.5">
              Preferred Development Scale
            </label>
            <select
              value={scale}
              onChange={(e) => setScale(e.target.value)}
              className="w-full rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-sm focus:border-blue-500 focus:outline-none"
            >
              {SCALES.map((s) => (
                <option key={s} value={s}>{s}</option>
              ))}
            </select>
          </div>
        </div>

        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pt-3 border-t border-slate-100">
          <p className="text-xs text-slate-500">
            Informational analysis only; not financial or legal advice.
          </p>
          <button
            type="submit"
            disabled={submitting}
            className="inline-flex items-center justify-center gap-2 rounded-xl bg-navy-900 px-6 py-3 text-sm font-semibold text-white shadow-sm hover:bg-blue-600 transition-colors disabled:opacity-60"
          >
            <Sparkles className="h-4 w-4" />
            Analyze Idea
            <ArrowRight className="h-4 w-4" />
          </button>
        </div>
      </form>
    </div>
  )
}
