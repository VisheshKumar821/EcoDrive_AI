import {
  Trophy,
  MapPin,
  Medal
} from "lucide-react";

function Leaderboard() {
  return (
    <div className="app">

      <h2>Leaderboard</h2>

      <section className="leaderboard">

        <h3>
          <Trophy size={23} color="#e5a000" />
          City Leaderboard
        </h3>

        <p className="leader-subtitle">
          Sample ranking of eco-friendly drivers
        </p>

        <div className="city-name">
          <MapPin size={17} />
          Greater Noida
          <p className="demo-status">
            Illustrative leaderboard data
          </p>

        </div>

        <div className="leader-item">
          <span className="rank">1</span>
          <div className="leader-info">
            <h4>Rahul Sharma</h4>
            <p>Green Score: 950</p>
          </div>
          <Medal color="#e5a000" size={25} />
        </div>

        <div className="leader-item">
          <span className="rank">2</span>
          <div className="leader-info">
            <h4>Priya Singh</h4>
            <p>Green Score: 870</p>
          </div>
          <Medal color="#999999" size={25} />
        </div>

        <div className="leader-item">
          <span className="rank">3</span>
          <div className="leader-info">
            <h4>Aman Verma</h4>
            <p>Green Score: 820</p>
          </div>
          <Medal color="#b87333" size={25} />
        </div>

      </section>

      <section className="states-section">

        <h2>State Pollution Overview</h2>

        <p>Sample comparison of CO₂ emissions across states</p>

        <div className="state-table">

          <div className="state-row state-heading">
            <span>Rank</span>
            <span>State</span>
            <span>CO₂ Emissions</span>
          </div>

          {[
            ["#1", "Uttar Pradesh", "94 g/km"],
            ["#2", "Maharashtra", "88 g/km"],
            ["#3", "Delhi", "82 g/km"],
            ["#4", "Bihar", "76 g/km"]
          ].map((state) => (
            <div className="state-row" key={state[0]}>
              <span>{state[0]}</span>
              <span>{state[1]}</span>
              <strong>{state[2]}</strong>
            </div>
          ))}

          <p className="demo-status">
            Illustrative demo data
          </p>

        </div>
      </section>

    </div>
  );
}

export default Leaderboard;