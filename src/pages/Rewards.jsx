import {
  Gift,
  Award,
  ShoppingBag,
  Bike
} from "lucide-react";

function Rewards({ greenPoints, rewardMessage, redeemReward }) {
  return (
    <div className="app">

      <section className="rewards">

        <h3>
          <Gift size={22} color="#176b3a" />
          Green Rewards
        </h3>

        <p>Earn points. Unlock exciting rewards.</p>
        <p className="demo-status">Demo rewards – redemption simulation</p>

        <div className="points-box">
          <h4>Your Green Points</h4>
          <p>{greenPoints} Points</p>
        </div>

        {rewardMessage && (
          <p className="reward-message">
            {rewardMessage}
          </p>
        )}

        <div className="reward-card">
          <div>
            <h4>Eco Champion</h4>
            <p>500 Green Points</p>
            <small>Demo reward points</small>
          </div>

          <Award size={30} color="#e5a000" />

          <button
            onClick={() => redeemReward(500, "Eco Champion")}
            disabled={greenPoints < 500}
          >
            {greenPoints < 500 ? "Not Enough Points" : "Redeem"}
          </button>
        </div>

        <div className="reward-card">
          <div>
            <h4>Shopping Voucher</h4>
            <p>1000 Green Points</p>
            <small>Demo reward points</small>
          </div>

          <ShoppingBag size={30} color="#21864a" />

          <button
            onClick={() => redeemReward(1000, "Shopping Voucher")}
            disabled={greenPoints < 1000}
          >
            {greenPoints < 1000 ? "Not Enough Points" : "Redeem"}
          </button>
        </div>

        <div className="reward-card">
          <div>
            <h4>Green Rider</h4>
            <p>2000 Green Points</p>
            <small>Demo reward points</small>
          </div>

          <Bike size={30} color="#21864a" />

          <button
            onClick={() => redeemReward(2000, "Green Rider")}
            disabled={greenPoints < 2000}
          >
            {greenPoints < 2000 ? "Not Enough Points" : "Redeem"}
          </button>
        </div>

      </section>

    </div>
  );
}

export default Rewards;