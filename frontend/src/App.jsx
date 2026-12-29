import { useEffect, useState } from 'react'
import './App.css'

function App() {
  const [summary, setSummary] = useState(null)
  const [error, setError] = useState('')
  
  useEffect(() => {
  fetch('http://127.0.0.1:8000/energy/summary')
    .then((response) => response.json())
    .then((data) => setSummary(data))
    .catch(() => setError('Unable to connect to GridWise backend.'))
  }, [])

  return (
    <div className="dashboard">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2>GridWise</h2>

        <nav>
          <p>Overview</p>
          <p>Energy Usage</p>
          <p>Analytics</p>
          <p>Settings</p>
        </nav>
      </aside>

      {/* Main dashboard */}
      <main className="main-content">

        {/* Header */}
        <header className="header">
          <h1>Energy Overview</h1>
          <p>Monitor your electricity consumption</p>
        </header>

        {/* Dashboard content */}
        <section className="dashboard-content">
          <h2>Welcome to GridWise!</h2>

          {error && <p>{error}</p>}
          {!summary && !error && <p>Loading energy data...</p>}

  {summary && (
    <div className="stats-grid">

      <div className="stat-card">
        <p>Total Consumption</p>
        <h3>{summary.total_consumption} kWh</h3>
      </div>

      <div className="stat-card">
        <p>Average Consumption</p>
        <h3>{summary.average_consumption} kWh</h3>
      </div>

      <div className="stat-card">
        <p>Peak Consumption</p>
        <h3>{summary.highest_consumption.consumption} kWh</h3>
        <small>{summary.highest_consumption.date}</small>
      </div>

    </div>
  )}
</section>
      

      </main>
    </div>
  )
}

export default App
