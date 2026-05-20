import { useEffect, useState } from 'react'
import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'

const API_URL = 'http://localhost:8000'

const metricCards = [
  { label: 'Feedback items', key: 'feedback_count' },
  { label: 'Themes detected', key: 'theme_count' },
  { label: 'High priority', key: 'high_priority_count' },
  { label: 'Enterprise signals', key: 'enterprise_signals' },
]

const sampleTrend = [
  { name: 'Mon', value: 12 },
  { name: 'Tue', value: 18 },
  { name: 'Wed', value: 14 },
  { name: 'Thu', value: 22 },
  { name: 'Fri', value: 29 },
  { name: 'Sat', value: 21 },
  { name: 'Sun', value: 26 },
]

function MetricCard({ label, value }) {
  return (
    <div className="rounded-2xl border border-white/10 bg-white/5 p-5 shadow-glow backdrop-blur">
      <p className="text-xs uppercase tracking-[0.24em] text-slate-400">{label}</p>
      <p className="mt-3 text-3xl font-semibold text-white">{value}</p>
    </div>
  )
}

function PriorityRow({ item, index }) {
  return (
    <div className="grid grid-cols-12 gap-3 border-b border-white/10 py-4 text-sm last:border-b-0">
      <div className="col-span-1 text-slate-400">{index + 1}</div>
      <div className="col-span-3 font-medium text-white">{item.theme}</div>
      <div className="col-span-2 text-slate-300">{item.rice_score}</div>
      <div className="col-span-2 text-slate-300">{item.churn_weight}</div>
      <div className="col-span-2 text-slate-300">{item.final_score}</div>
      <div className="col-span-2 text-right text-amber-300">Prioritize</div>
    </div>
  )
}

function App() {
  const [dashboard, setDashboard] = useState(null)

  useEffect(() => {
    fetch(`${API_URL}/dashboard`)
      .then((response) => response.json())
      .then(setDashboard)
      .catch(() => setDashboard(null))
  }, [])

  const overview = dashboard?.overview ?? {
    feedback_count: 5,
    theme_count: 4,
    high_priority_count: 2,
    enterprise_signals: 3,
  }

  const themes = dashboard?.themes ?? []
  const priorities = dashboard?.priorities ?? []
  const report = dashboard?.report ?? {
    executive_summary:
      'Product feedback is concentrated around enterprise blockers, billing friction, and onboarding issues that should be addressed first.',
  }

  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top_left,_rgba(249,115,22,0.16),_transparent_28%),radial-gradient(circle_at_top_right,_rgba(56,189,248,0.12),_transparent_24%),linear-gradient(180deg,#020617_0%,#0f172a_100%)] px-4 py-6 text-slate-100 md:px-8 lg:px-10">
      <div className="mx-auto max-w-7xl">
        <header className="mb-8 rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
          <div className="flex flex-col gap-6 lg:flex-row lg:items-end lg:justify-between">
            <div>
              <p className="text-xs uppercase tracking-[0.32em] text-orange-300">AI Product Ops Console</p>
              <h1 className="mt-3 max-w-3xl text-4xl font-semibold leading-tight text-white md:text-5xl">
                AI Product Feedback Intelligence System
              </h1>
              <p className="mt-4 max-w-2xl text-sm leading-6 text-slate-300 md:text-base">
                An internal product intelligence layer that converts support tickets, reviews, surveys,
                and interviews into prioritized roadmap decisions.
              </p>
            </div>
            <div className="grid gap-3 rounded-2xl border border-white/10 bg-slate-950/60 p-4 text-sm text-slate-300">
              <div className="flex justify-between gap-6"><span>Workflow</span><span className="text-white">Feedback → AI → Prioritization</span></div>
              <div className="flex justify-between gap-6"><span>Status</span><span className="text-emerald-300">Operational</span></div>
              <div className="flex justify-between gap-6"><span>Mode</span><span className="text-orange-300">Human-in-the-loop</span></div>
            </div>
          </div>
        </header>

        <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {metricCards.map((card) => (
            <MetricCard key={card.key} label={card.label} value={overview[card.key] ?? 0} />
          ))}
        </section>

        <section className="mt-8 grid gap-6 xl:grid-cols-[1.3fr_0.7fr]">
          <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
            <div className="flex items-center justify-between gap-4">
              <div>
                <p className="text-xs uppercase tracking-[0.28em] text-slate-400">Trend analysis</p>
                <h2 className="mt-2 text-xl font-semibold text-white">Weekly feedback velocity</h2>
              </div>
              <div className="rounded-full border border-white/10 bg-white/5 px-3 py-1 text-xs text-slate-300">
                AI-assisted signal density
              </div>
            </div>
            <div className="mt-6 h-72">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={sampleTrend}>
                  <defs>
                    <linearGradient id="trendFill" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#f97316" stopOpacity={0.65} />
                      <stop offset="95%" stopColor="#f97316" stopOpacity={0.03} />
                    </linearGradient>
                  </defs>
                  <CartesianGrid stroke="rgba(255,255,255,0.08)" vertical={false} />
                  <XAxis dataKey="name" stroke="rgba(226,232,240,0.5)" />
                  <YAxis stroke="rgba(226,232,240,0.5)" />
                  <Tooltip contentStyle={{ background: '#0f172a', border: '1px solid rgba(255,255,255,0.12)' }} />
                  <Area type="monotone" dataKey="value" stroke="#fb923c" fill="url(#trendFill)" strokeWidth={3} />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
            <p className="text-xs uppercase tracking-[0.28em] text-slate-400">Executive summary</p>
            <h2 className="mt-2 text-xl font-semibold text-white">Weekly product intelligence brief</h2>
            <p className="mt-4 text-sm leading-6 text-slate-300">{report.executive_summary}</p>
            <div className="mt-6 space-y-3">
              {themes.slice(0, 3).map((theme) => (
                <div key={theme.theme} className="rounded-2xl border border-white/10 bg-slate-950/50 p-4">
                  <div className="flex items-center justify-between gap-4">
                    <div>
                      <p className="text-sm font-medium text-white">{theme.theme}</p>
                      <p className="text-xs text-slate-400">{theme.count} related feedback items</p>
                    </div>
                    <span className="rounded-full bg-orange-500/15 px-3 py-1 text-xs text-orange-200">{theme.urgency}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section className="mt-8 grid gap-6 lg:grid-cols-[1.25fr_0.75fr]">
          <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
            <div className="flex items-center justify-between gap-4">
              <div>
                <p className="text-xs uppercase tracking-[0.28em] text-slate-400">Priority queue</p>
                <h2 className="mt-2 text-xl font-semibold text-white">AI-ranked roadmap candidates</h2>
              </div>
              <p className="text-sm text-slate-400">RICE + churn risk + strategic fit</p>
            </div>
            <div className="mt-6">
              {priorities.map((item, index) => (
                <PriorityRow key={item.theme} item={item} index={index} />
              ))}
            </div>
          </div>

          <div className="rounded-3xl border border-white/10 bg-white/5 p-6 shadow-glow backdrop-blur">
            <p className="text-xs uppercase tracking-[0.28em] text-slate-400">Theme intelligence</p>
            <h2 className="mt-2 text-xl font-semibold text-white">Recurring issues</h2>
            <div className="mt-5 space-y-4">
              {themes.map((theme) => (
                <div key={theme.theme} className="rounded-2xl border border-white/10 bg-slate-950/50 p-4">
                  <div className="flex items-center justify-between gap-4">
                    <div>
                      <p className="font-medium text-white">{theme.theme}</p>
                      <p className="text-xs text-slate-400">{theme.sample_quotes[0]}</p>
                    </div>
                    <div className="text-right">
                      <p className="text-sm text-slate-300">{theme.count}</p>
                      <p className="text-xs text-slate-500">signals</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>
      </div>
    </div>
  )
}

export default App
