import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import {
  AlertTriangle,
  Award,
  BarChart3,
  BookOpen,
  Check,
  ChevronDown,
  Compass,
  Copy,
  Cpu,
  DollarSign,
  FileText,
  GitCompare,
  Info,
  Layers,
  Lightbulb,
  Loader2,
  Map,
  Printer,
  Scale,
  ShieldAlert,
  Sparkles,
} from 'lucide-react'
import { getReportById } from '../api/client'
import OverviewSection from '../components/sections/OverviewSection'
import ImplementationsSection from '../components/sections/ImplementationsSection'
import { SuccessSection, FailureSection } from '../components/sections/SuccessFailureSection'
import CompetitorSection from '../components/sections/CompetitorSection'
import ImprovementsSection from '../components/sections/ImprovementsSection'
import FutureScopeSection from '../components/sections/FutureScopeSection'
import CapitalSection from '../components/sections/CapitalSection'
import TechStackSection from '../components/sections/TechStackSection'
import MarketFeasibilitySection from '../components/sections/MarketFeasibilitySection'
import RiskSection from '../components/sections/RiskSection'
import RoadmapSection from '../components/sections/RoadmapSection'
import RecommendationSection from '../components/sections/RecommendationSection'
import SourcesSection from '../components/sections/SourcesSection'
import IdeaEvolutionModal from '../components/IdeaEvolutionModal'

const SECTIONS = [
  { id: 'overview', code: 'A', label: 'Idea Overview', icon: FileText },
  { id: 'implementations', code: 'B', label: 'Existing Implementations', icon: Layers },
  { id: 'success', code: 'C', label: 'Success Analysis', icon: Award },
  { id: 'failure', code: 'D', label: 'Failure Analysis', icon: AlertTriangle },
  { id: 'competitors', code: 'E', label: 'Competitor Analysis', icon: Scale },
  { id: 'improvements', code: 'F', label: 'Improvement Opportunities', icon: Lightbulb },
  { id: 'future', code: 'G', label: 'Future Scope', icon: Sparkles },
  { id: 'capital', code: 'H', label: 'Capital Estimation', icon: DollarSign },
  { id: 'tech', code: 'I', label: 'Technology Stack', icon: Cpu },
  { id: 'market', code: 'J', label: 'Market & Feasibility', icon: BarChart3 },
  { id: 'risks', code: 'K', label: 'Risk Analysis', icon: ShieldAlert },
  { id: 'roadmap', code: 'L', label: 'Implementation Roadmap', icon: Map },
  { id: 'recommendation', code: 'M', label: 'Final Recommendation', icon: Compass },
  { id: 'sources', code: 'N', label: 'Sources & References', icon: BookOpen },
]

export default function DashboardPage() {
  const { id } = useParams()
  const [report, setReport] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [activeTab, setActiveTab] = useState('overview')
  const [mobileNavOpen, setMobileNavOpen] = useState(false)
  const [copied, setCopied] = useState(false)
  const [showEvolve, setShowEvolve] = useState(false)

  useEffect(() => {
    let active = true
    setLoading(true)
    getReportById(id)
      .then((data) => {
        if (active) {
          setReport(data)
          setError(null)
        }
      })
      .catch(() => {
        if (active) setError('Could not load this analysis report. It may not exist or the server is offline.')
      })
      .finally(() => {
        if (active) setLoading(false)
      })
    return () => {
      active = false
    }
  }, [id])

  function handleCopy() {
    if (!report) return
    const text = `${report.overview.idea_title}\n\nSummary:\n${report.overview.summary}\n\nVerdict:\n${report.final_recommendation.balanced_verdict}`
    navigator.clipboard.writeText(text)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  if (loading) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-blue-600" />
      </div>
    )
  }

  if (error || !report) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-16 text-center">
        <h2 className="text-xl font-bold text-navy-900">Report Not Found</h2>
        <p className="mt-2 text-sm text-slate-600">{error}</p>
        <Link
          to="/submit"
          className="mt-6 inline-flex rounded-xl bg-navy-900 px-5 py-2.5 text-sm font-semibold text-white"
        >
          Analyze a New Idea
        </Link>
      </div>
    )
  }

  const activeMeta = SECTIONS.find((s) => s.id === activeTab) || SECTIONS[0]

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
      {/* Demo Mode Banner */}
      {report.is_demo_mode && (
        <div className="mb-6 flex items-start gap-3 rounded-2xl border border-amber-300 bg-amber-50 p-4 text-sm text-amber-900 no-print">
          <Info className="h-5 w-5 shrink-0 text-amber-600 mt-0.5" />
          <div>
            <strong className="font-bold">Demo Mode Active:</strong>{' '}
            {report.demo_mode_reason ||
              'Displayed sample research data because live API keys are not configured.'}
          </div>
        </div>
      )}

      {/* Report Header */}
      <div className="mb-6 flex flex-col gap-4 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm lg:flex-row lg:items-center lg:justify-between">
        <div>
          <div className="flex flex-wrap items-center gap-2 text-xs font-semibold text-blue-600">
            <span>{report.domain}</span>
            <span>•</span>
            <span>{report.location}</span>
            <span>•</span>
            <span>{report.development_scale}</span>
          </div>
          <h1 className="mt-1 text-2xl font-extrabold text-navy-900">
            {report.idea_name || report.overview?.idea_title}
          </h1>
        </div>

        <div className="flex flex-wrap items-center gap-2.5 no-print">
          <button
            type="button"
            onClick={() => setShowEvolve(true)}
            className="inline-flex items-center gap-1.5 rounded-xl bg-blue-600 px-4 py-2 text-xs font-semibold text-white hover:bg-blue-700 transition-colors"
          >
            <GitCompare className="h-4 w-4" />
            Evolve Idea
          </button>
          <button
            type="button"
            onClick={handleCopy}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
          >
            {copied ? <Check className="h-4 w-4 text-emerald-600" /> : <Copy className="h-4 w-4" />}
            {copied ? 'Copied' : 'Copy Summary'}
          </button>
          <button
            type="button"
            onClick={() => window.print()}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
          >
            <Printer className="h-4 w-4" />
            Print / PDF
          </button>
        </div>
      </div>

      {/* Mobile Section Selector */}
      <div className="mb-5 lg:hidden no-print">
        <button
          type="button"
          onClick={() => setMobileNavOpen(!mobileNavOpen)}
          className="flex w-full items-center justify-between rounded-xl border border-slate-200 bg-white px-4 py-3 text-sm font-semibold text-navy-900 shadow-sm"
        >
          <span>
            {activeMeta.code}. {activeMeta.label}
          </span>
          <ChevronDown className={`h-4 w-4 transition-transform ${mobileNavOpen ? 'rotate-180' : ''}`} />
        </button>
        {mobileNavOpen && (
          <div className="mt-2 rounded-xl border border-slate-200 bg-white p-2 shadow-md grid grid-cols-1 sm:grid-cols-2 gap-1">
            {SECTIONS.map((s) => {
              const Icon = s.icon
              return (
                <button
                  key={s.id}
                  onClick={() => {
                    setActiveTab(s.id)
                    setMobileNavOpen(false)
                  }}
                  className={`flex items-center gap-2.5 rounded-lg px-3 py-2 text-left text-xs font-medium ${
                    activeTab === s.id
                      ? 'bg-navy-900 text-white'
                      : 'text-slate-700 hover:bg-slate-100'
                  }`}
                >
                  <Icon className="h-4 w-4 shrink-0" />
                  <span>
                    {s.code}. {s.label}
                  </span>
                </button>
              )
            })}
          </div>
        )}
      </div>

      {/* Main Layout: Sidebar + Content */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        <aside className="hidden lg:block lg:col-span-3 no-print">
          <div className="sticky top-24 rounded-2xl border border-slate-200 bg-white p-3 shadow-sm space-y-1">
            {SECTIONS.map((s) => {
              const Icon = s.icon
              const active = activeTab === s.id
              return (
                <button
                  key={s.id}
                  onClick={() => setActiveTab(s.id)}
                  className={`flex w-full items-center gap-2.5 rounded-xl px-3 py-2.5 text-left text-xs font-semibold transition-colors ${
                    active
                      ? 'bg-navy-900 text-white shadow-sm'
                      : 'text-slate-600 hover:bg-slate-100 hover:text-navy-900'
                  }`}
                >
                  <Icon className={`h-4 w-4 shrink-0 ${active ? 'text-blue-400' : 'text-slate-400'}`} />
                  <span className="truncate">
                    {s.code}. {s.label}
                  </span>
                </button>
              )
            })}
          </div>
        </aside>

        <main className="lg:col-span-9 space-y-6">
          {activeTab === 'overview' && <OverviewSection data={report.overview} />}
          {activeTab === 'implementations' && <ImplementationsSection data={report.existing_implementations} />}
          {activeTab === 'success' && <SuccessSection data={report.success_analysis} />}
          {activeTab === 'failure' && <FailureSection data={report.failure_analysis} />}
          {activeTab === 'competitors' && <CompetitorSection data={report.competitor_analysis} />}
          {activeTab === 'improvements' && <ImprovementsSection data={report.improvement_opportunities} />}
          {activeTab === 'future' && <FutureScopeSection data={report.future_scope} />}
          {activeTab === 'capital' && <CapitalSection data={report.capital_estimation} />}
          {activeTab === 'tech' && <TechStackSection data={report.technology_stack} />}
          {activeTab === 'market' && <MarketFeasibilitySection data={report.market_feasibility} />}
          {activeTab === 'risks' && <RiskSection data={report.risk_analysis} />}
          {activeTab === 'roadmap' && <RoadmapSection data={report.implementation_roadmap} />}
          {activeTab === 'recommendation' && <RecommendationSection data={report.final_recommendation} />}
          {activeTab === 'sources' && <SourcesSection sources={report.sources} />}

          <div className="rounded-xl border border-slate-200 bg-slate-100/70 p-4 text-xs text-slate-500">
            {report.disclaimer}
          </div>
        </main>
      </div>

      {showEvolve && (
        <IdeaEvolutionModal
          report={report}
          onClose={() => setShowEvolve(false)}
          onApplyUpdatedReport={(updated) => {
            setReport(updated)
            setShowEvolve(false)
            setActiveTab('overview')
          }}
        />
      )}
    </div>
  )
}
