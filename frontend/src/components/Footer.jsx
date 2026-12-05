import { Link } from 'react-router-dom'
import { Compass, Github } from 'lucide-react'

export default function Footer() {
  return (
    <footer className="border-t border-slate-200 bg-navy-900 text-slate-300 no-print">
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 gap-8 md:grid-cols-4">
          <div className="md:col-span-2">
            <div className="flex items-center gap-2.5 text-white">
              <Compass className="h-6 w-6 text-blue-400" />
              <span className="text-lg font-bold tracking-tight">IDEAINTEL</span>
            </div>
            <p className="mt-3 max-w-md text-sm text-slate-400 leading-relaxed">
              Research. Validate. Improve. Innovate. An AI-powered Idea Research, Validation,
              Feasibility, and Innovation Intelligence Platform.
            </p>
            <p className="mt-4 text-xs text-slate-500">
              Disclaimer: Reports are for informational and research purposes only and do not
              constitute professional financial, legal, medical, or investment advice.
            </p>
          </div>

          <div>
            <h4 className="text-xs font-semibold uppercase tracking-wider text-white">Platform</h4>
            <ul className="mt-3 space-y-2 text-sm">
              <li><Link to="/submit" className="hover:text-white transition-colors">Analyze an Idea</Link></li>
              <li><Link to="/explore" className="hover:text-white transition-colors">Explore History</Link></li>
              <li><Link to="/about" className="hover:text-white transition-colors">About IDEAINTEL</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="text-xs font-semibold uppercase tracking-wider text-white">Resources</h4>
            <ul className="mt-3 space-y-2 text-sm">
              <li><Link to="/about#contact" className="hover:text-white transition-colors">Contact</Link></li>
              <li><Link to="/about#privacy" className="hover:text-white transition-colors">Privacy Policy</Link></li>
              <li><Link to="/about#terms" className="hover:text-white transition-colors">Terms &amp; Conditions</Link></li>
              <li>
                <a
                  href="https://github.com/"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1.5 hover:text-white transition-colors"
                >
                  <Github className="h-4 w-4" />
                  GitHub Repository
                </a>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-10 border-t border-slate-800 pt-6 text-xs text-slate-500 flex flex-col sm:flex-row items-center justify-between gap-2">
          <span>© {new Date().getFullYear()} IDEAINTEL. All rights reserved.</span>
          <span>Evidence-backed innovation intelligence</span>
        </div>
      </div>
    </footer>
  )
}
