import {
  Leaf,
  Car,
  Zap,
  ShieldAlert
} from "lucide-react";

function Home({ co2, risk, greenPoints }) {
  return (
    <div className="app">

      <header className="header">
        <div className="logo">
          <Leaf size={32} />
          <div>
            <h1>EcoDrive</h1>
            <p>Drive Green. Live Clean.</p>
          </div>
        </div>
      </header>

      <section className="welcome">
        <h2>Welcome to EcoDrive</h2>
        <p>Make every journey greener.</p>
      </section>

      <section className="dashboard">

        <div className="card">
          <Leaf color="green" />
          <h3>Current CO₂ Emmission</h3>
          <h2>{co2} g/km</h2>
        
        </div>

        <div className="card">
          <Car color="green" />
          <h3>Distance</h3>
          <h2>32 km</h2>
          <p>Distance covered</p>
          
        </div>

        <div className="card">
          <Zap color="green" />
          <h3>Green Points</h3>
          <h2>{greenPoints}</h2>
          <p>Available Points</p>
        </div>

        <div className="card">
          <ShieldAlert
            color={
              risk?.toLowerCase() === "low"
                ? "#176b3a"
                : risk?.toLowerCase() === "medium"
                  ? "#e5a000"
                  : "#dc2626"
            }
          />
          <h3> Vehicle Risk</h3>
          <h2>{risk?.toUpperCase()}</h2>
          <p>Based on vehicle data</p>
        </div>

      </section>

      <section className="vehicle">
        <h3>My Vehicle</h3>
        <p>Mercedes Maybach</p>

        <div className="connection-status">
          <span className="status-dot"></span>
          Vehicle Data Synced
        </div>

        <button className="connect-btn" disabled>
          Vehicle Connected
        </button>
      </section>

      <section className="emission">
        <h3>Emission Overview</h3>
        <div className="emission-info">
          <h2>{co2} g/km CO₂</h2>
        </div>
        <p className="progress-text">
          CO₂ emission estimate based on vehicle API data.
        </p>
      </section>

    </div>
  );
}

export default Home;