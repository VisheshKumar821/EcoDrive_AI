function Analytics({ vehicle, weeklyData, maxWeeklyAverage, loading, lastUpdated, getVehicleData }) {
  return (
    <div className="app">

      <h2>Pollution Analytics</h2>

      <div className="analytics-section">

        <h2>Vehicle Analytics</h2>

        <div className="analytics-card">
          <h3>Fuel Rate</h3>
          <p>{Number(vehicle.fuel_rate_proxy).toFixed(2)}</p>
          <small>Fuel rate proxy (API value)</small>
        </div>

        <div className="analytics-card">
          <h3>CO₂ Per Hour</h3>
          <p>{Number(vehicle.co2_g_per_hour_illustrative).toFixed(2)} g</p>
        </div>

        <div className="analytics-card">
          <h3>CO₂ Per KM</h3>
          <p>{Number(vehicle.co2_g_per_km_illustrative).toFixed(2)} g/km</p>
        </div>

        <div className="analytics-card">
          <h3>Pollution Risk</h3>
          <p>{vehicle.risk_level?.toUpperCase()}</p>
        </div>

        <div className="analytics-card">
          <h3>Vehicle Status</h3>
          <p>
            {vehicle.risk_level?.toLowerCase() === "low"
              ? "Normal"
              : "Attention Required"}
          </p>
        </div>

        <div className="analytics-card">
          <h3>Anomaly Detection</h3>
          <p>
            {vehicle.is_anomaly === true
              ? "Anomaly Detected"
              : vehicle.is_anomaly === false
                ? "Normal Activity"
                : "Data Unavailable"}
          </p>
        </div>

      </div>

      <button className="refresh-btn" onClick={getVehicleData} disabled={loading}>
        {loading ? "Updating..." : "↻ Refresh Vehicle Data"}
      </button>

      {lastUpdated && (
        <p className="refresh-message">
          Last updated: {lastUpdated}
        </p>
      )}

      <section className="weekly-chart">
        <h3>Sample Weekly CO₂ Report</h3>
        <p>IIlustrative data for demonstration only</p>

        <div className="chart">
          {weeklyData.map((item) => (
            <div className="bar-item" key={item.day}>
              <div
                className="bar"
                style={{
                  height: `${item.average > 0 ? Math.max((item.average / maxWeeklyAverage) * 100, 8) : 0}%`
                }}
              ></div>
              <span>{item.day}</span>
            </div>
          ))}
        </div>
      </section>

    </div>
  );
}

export default Analytics;