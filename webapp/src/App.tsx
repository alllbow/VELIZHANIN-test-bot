import { useEffect, useState } from 'react'

type Player = { name: string; score: string; time?: string }

const queryApi = (() => {
  try {
    return new URLSearchParams(window.location.search).get('api') || ''
  } catch {
    return ''
  }
})()
const API_BASE = queryApi || (import.meta.env.VITE_API_BASE as string) || ''

const App = () => {
  const [players, setPlayers] = useState<Player[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const controller = new AbortController()
    const fetchData = async () => {
      try {
        setLoading(true)
        const resp = await fetch(`${API_BASE}/api/leaderboard`, {
          headers: {
            'X-Telegram-Init-Data': (window as any).Telegram?.WebApp?.initData || ''
          },
          signal: controller.signal,
        })
        if (!resp.ok) throw new Error(`HTTP ${resp.status}`)
        const data = await resp.json()
        setPlayers(Array.isArray(data?.players) ? data.players : [])
      } catch (e: any) {
        setError(e?.message || 'Ошибка загрузки')
      } finally {
        setLoading(false)
      }
    }
    fetchData()
    return () => controller.abort()
  }, [])

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      <div className="mx-auto max-w-md px-4 py-6">
        <div className="mb-5 text-center">
          <h1 className="text-2xl font-bold tracking-tight text-white">Результаты викторины</h1>
          <p className="text-sm text-white/80">Обновляется автоматически</p>
        </div>

        {loading && (
          <div className="rounded-lg border border-white/20 bg-white/5 p-4 text-white">Загрузка…</div>
        )}

        {error && (
          <div className="rounded-lg border border-white/30 bg-white/10 p-4 text-white">{error}</div>
        )}

        {!loading && !error && (
          <div className="space-y-3">
            {players.map((p, idx) => (
              <div key={idx} className="flex items-center justify-between rounded-xl border border-white/20 bg-white/5 px-4 py-3 shadow-sm text-white">
                <div className="min-w-0">
                  <div className="truncate font-medium text-white">{p.name}</div>
                  {p.time ? <div className="truncate text-xs text-white/80">{p.time}</div> : null}
                </div>
                <div className="ml-3 shrink-0 rounded-lg bg-white/10 px-3 py-1 text-sm font-semibold text-white">
                  {p.score}
                </div>
              </div>
            ))}
            {players.length === 0 && (
              <div className="rounded-lg border border-white/20 bg-white/5 p-4 text-white">Пока нет результатов</div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App