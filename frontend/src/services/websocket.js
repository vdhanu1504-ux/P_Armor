export function createTelemetrySocket(onMessage, onStatus) {
  const socket = new WebSocket('ws://127.0.0.1:8000/ws/telemetry')

  socket.onopen = () => {
    console.log('WebSocket connected')
    onStatus?.(true)
  }

  socket.onmessage = (event) => {
    const data = JSON.parse(event.data)
    onMessage?.(data)
  }

  socket.onerror = (error) => {
    console.error('WebSocket error:', error)
  }

  socket.onclose = () => {
    console.log('WebSocket disconnected')
    onStatus?.(false)
  }

  return socket
}