import { useEffect, useState } from 'react'
import api from '../services/api'
import { createTelemetrySocket } from '../services/websocket'
import MetricCard from '../components/MetricCard'
import LiveStatus from '../components/LiveStatus'
import SensorChart from '../components/SensorChart'
import AlertTable from '../components/AlertTable'

export default function Dashboard() {
  const [connected, setConnected] = useState(false)
  const [live, setLive] = useState([])
  const [assets, setAssets] = useState([])
  const [anomalies, setAnomalies] = useState([])

  useEffect(() => {
    api.get('/assets').then((res) => setAssets(res.data)).catch(() => {})
    api.get('/telemetry?limit=20').then((res) => setLive(res.data)).catch(() => {})

     const socket = createTelemetrySocket(
    (msg) => setLive((prev) => [msg, ...prev].slice(0, 20)),
    setConnected
  )
    socket.onopen = () => setConnected(true)
    socket.onclose = () => setConnected(false)

    return () => socket.close()
  }, [])

  return (
    <div className="page">
      <div className="top-row">
        <MetricCard title="Assets" value={assets.length} subtitle="Registered machines" />
        <MetricCard title="Live Rows" value={live.length} subtitle="Streaming telemetry" />
        <MetricCard title="Anomalies" value={anomalies.length} subtitle="Detected events" />
        <LiveStatus connected={connected} />
      </div>
      <SensorChart data={live} />
      <AlertTable rows={anomalies} />
    </div>
  )
}