import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  ArrowRight,
  BarChart3,
  Cpu,
  DollarSign,
  Globe,
  Lightbulb,
  Map,
  Search,
  ShieldCheck,
  TrendingUp,
} from 'lucide-react'

const EXAMPLE_IDEAS = [
  {
    title: 'AI-powered rural healthcare system',
    domain: 'Healthcare',
  },
  {
    title: 'Smart waste management for cities',
    domain: 'Sustainability',
  },
  {
    title: 'Online platform for sharing medical records',
    domain: 'Healthcare',
  },
  {
    title: 'IoT-based water leakage detection',
    domain: 'Smart Cities',
  },
  {
    title: 'Food redistribution platform',
    domain: 'Sustainability',
  },
]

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

const FEATURES = [
  { icon: Search, title: 'Existing Idea Detection', desc: 'Discover startups, open-source tools, government programs, and research prototypes.' },
  { icon: ShieldCheck, title: 'Success & Failure Analysis', desc: 'Investigate what drove real-world adoption and what caused documented failures.' },
  { icon: Lightbulb, title: 'Improvement Suggestions', desc: 'Get at least five specific, actionable upgrades tailored to your idea.' },
  { icon: TrendingUp, title: 'Future Scope Analysis', desc: 'Separate near-term opportunities from medium-term and speculative scenarios.' },
  { icon: DollarSign, title: 'Capital Estimation', desc: 'Programmatic Prototype, MVP, Launch, Scaling, and monthly OpEx estimates.' },
  { icon: BarChart3, title: 'Market & Competitor Research', desc: 'Structured competitor comparison tables and honest feasibility checks.' },
  { icon: Cpu, title: 'Technology Recommendations', desc: 'Practical, non-bloated stack recommendations with alternatives.' },
  { icon: Map, title: 'Implementation Roadmap', desc: 'Six-phase execution plan calibrated to your target development scale.' },
]

const STEPS = [
  { num: '01', title: 'Enter your idea', desc: 'Describe your concept, domain, target market, and intended scale.' },
  { num: '02', title: 'AI researches existing implementations', desc: 'Tavily web search gathers live evidence without fabricating sources.' },
  { num: '03', title: 'Analyze feasibility, costs & opportunities', desc: 'Modular AI analysis and Python capital estimation evaluate every angle.' },
  { num: '04', title: 'Get your comprehensive idea report', desc: 'Review 14 structured modules, evolve your idea, and export.' },
]

export default function LandingPage() {
  const navigate = useNavigate()
  const [ideaText, setIdeaText] = useState('')
  const [domain, setDomain] = useState('Healthcare')

  function handleAnalyze(e) {
    e.preventDefault()
    navigate('/submit', {
      state: {
        idea_description: ideaText.trim(),
        domain,
      },
    })
  }

  function handleExample(ex) {
    setIdeaText(ex.title)
    setDomain(ex.domain)
  }

  return (
    <div>
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-navy-900 text-white">
        <div className="mx-auto max-w-7xl px-4 py-20 sm:px-6 lg:px-8 lg:py-24">
          <div className="mx-auto max-w-3xl text-center">
            <span className="inline-flex items-center gap-2 rounded-full border border-blue-400/30 bg-blue-500/10 px-3.5 py-1 text-xs font-semibold text-blue-300">
              <Globe className="h-3.5 w-3.5" />
              Research. Validate. Improve. Innovate.
            </span>
            <h1 className="mt-5 text-4xl font-extrabold tracking-tight sm:text-5xl lg:text-6xl">
              Every Great Innovation Starts With an Idea.
            </h1>
            <p className="mt-5 text-base sm:text-lg text-slate-300 leading-relaxed">
              Discover what already exists, understand what worked, uncover what failed, and find
              opportunities to build something better.
            </p>
          </div>

          {/* Search Input Card */}
          <form
            onSubmit={handleAnalyze}
            className="mx-auto mt-10 max-w-4xl rounded-2xl border border-slate-700/80 bg-white p-3 sm:p-4 shadow-xl"
          >
            <div className="flex flex-col gap-3 md:flex-row md:items-center">
              <input
                type="text"
                value={ideaText}
                onChange={(e) => setIdeaText(e.target.value)}
                placeholder="Describe your idea or the problem you want to solve..."
                className="flex-1 rounded-xl border border-slate-200 px-4 py-3.5 text-sm sm:text-base text-slate-900 placeholder-slate-400 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500/20"
              />
              <select
                value={domain}
                onChange={(e) => setDomain(e.target.value)}
                aria-label="Select domain"
                className="rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-3.5 text-sm font-medium text-slate-700 focus:border-blue-500 focus:outline-none"
              >
                {DOMAINS.map((d) => (
                  <option key={d} value={d}>{d}</option>
                ))}
              </select>
              <button
                type="submit"
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-blue-600 px-6 py-3.5 text-sm font-semibold text-white shadow-sm hover:bg-blue-700 transition-colors shrink-0"
              >
                Analyze My Idea
                <ArrowRight className="h-4 w-4" />
              </button>
            </div>

            <div className="mt-3 flex flex-wrap items-center gap-2 px-1">
              <span className="text-xs font-medium text-slate-500">Examples:</span>
              {EXAMPLE_IDEAS.map((ex) => (
                <button
                  key={ex.title}
                  type="button"
                  onClick={() => handleExample(ex)}
                  className="rounded-full bg-slate-100 px-3 py-1 text-xs font-medium text-slate-700 hover:bg-blue-50 hover:text-blue-700 transition-colors"
                >
                  {ex.title}
                </button>
              ))}
            </div>
          </form>
        </div>
      </section>

      {/* Capabilities Grid */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="text-center max-w-2xl mx-auto mb-12">
          <h2 className="text-3xl font-extrabold text-navy-900">
            Evidence-Backed Idea Intelligence
          </h2>
          <p className="mt-3 text-slate-600 text-sm sm:text-base">
            Every submission is evaluated across 14 structured modules—separating verified facts
            from AI interpretations and programmatic financial estimates.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
          {FEATURES.map((f) => {
            const Icon = f.icon
            return (
              <div
                key={f.title}
                className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:shadow-md hover:border-blue-200 transition-all"
              >
                <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-50 text-blue-600 mb-4">
                  <Icon className="h-5 w-5" />
                </div>
                <h3 className="text-base font-bold text-navy-900">{f.title}</h3>
                <p className="mt-2 text-sm text-slate-600 leading-relaxed">{f.desc}</p>
              </div>
            )
          })}
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="border-t border-slate-200 bg-white py-16">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-12">
            <h2 className="text-3xl font-extrabold text-navy-900">How IDEAINTEL Works</h2>
            <p className="mt-3 text-sm sm:text-base text-slate-600">
              From raw concept to structured validation in four transparent stages.
            </p>
          </div>

          <div className="grid grid-cols-1 gap-6 md:grid-cols-4">
            {STEPS.map((s) => (
              <div key={s.num} className="rounded-2xl border border-slate-200 bg-slate-50/70 p-6">
                <span className="text-xs font-extrabold tracking-widest text-blue-600">
                  STEP {s.num}
                </span>
                <h3 className="mt-2 text-base font-bold text-navy-900">{s.title}</h3>
                <p className="mt-2 text-sm text-slate-600 leading-relaxed">{s.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  )
}
