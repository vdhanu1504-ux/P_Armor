export default function AlertTable({ rows = [] }) {
  return (
    <div className="card">
      <h3>Alerts</h3>
      <table className="table">
        <thead>
          <tr>
            <th>Asset</th>
            <th>Severity</th>
            <th>Message</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((r, idx) => (
            <tr key={idx}>
              <td>{r.asset_id}</td>
              <td>{r.severity}</td>
              <td>{r.message}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}