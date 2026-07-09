export default function LiveStatus({ connected }) {
  return (
    <div className={`status ${connected ? 'online' : 'offline'}`}>
      {connected ? 'Live' : 'Disconnected'}
    </div>
  )
}