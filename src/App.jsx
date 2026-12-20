import { useState, useEffect } from "react";

import {
  Leaf,
  Car,
  Zap,
  ShieldAlert,
  Trophy,
  Gift,
  ShoppingBag,
  Bike,
  Award,
  Medal,
  MapPin,
  Home,
  ChartNoAxesColumnIncreasing,
  UserRound
} from "lucide-react";
import "./App.css";
import HomePage from "./pages/Home";
import Analytics from "./pages/Analytics";
import Leaderboard from "./pages/Leaderboard";
import Rewards from "./pages/Rewards";
import Profile from "./pages/Profile";

function App() {
  const API_URL = "https://qjs6gsppf4fsltb5mcdledek4y0bzjnd.lambda-url.ap-south-1.on.aws/data/latest/ECO001";
  const [activeTab, setActiveTab] =
    useState("home");
  const [greenPoints, setGreenPoints] = useState(1200);
  const [rewardMessage, setRewardMessage] = useState("");
  const [profileName, setProfileName] = useState("EcoDrive User");
  const [vehicleName, setVehicleName] = useState("");
  const [vehicleRecords, setVehicleRecords] = useState([]);
  const [isEditingProfile, setIsEditingProfile] = useState(false);
  useEffect(() => {
    const savedProfile = JSON.parse(
      localStorage.getItem("ecodriveProfile")
    );

    if (savedProfile) {
      setProfileName(savedProfile.profileName);
      setVehicleName(savedProfile.vehicleName);
    }
  }, []);

  const [co2, setCo2] = useState(2.4);
  const [risk, setRisk] = useState("Low");
  const [vehicle, setVehicle] = useState({
    fuel_rate_proxy: 0,
    co2_g_per_hour_illustrative: 0,
    co2_g_per_km_illustrative: 0,
    is_anomaly: false,
    risk_level: "Low"
  });
  const [loading, setLoading] = useState(false);
  const [lastUpdated, setLastUpdated] = useState("");

  const getVehicleData = async () => {
    setLoading(true);

    try {
      const res = await fetch(API_URL);

      if (!res.ok) {
        throw new Error("Failed to fetch vehicle data");
      }
      const data = await res.json();

      const latestData = Array.isArray(data)
        ? data.reduce((latest, current) =>
          new Date(current.timestamp) > new Date(latest.timestamp)
            ? current
            : latest
        )
        : data;

      if (!latestData || typeof latestData !== "object") {
        throw new Error("No vehicle data available");
      }

      setVehicleRecords(Array.isArray(data) ? data : [data]);

      const updatedVehicle = {
        fuel_rate_proxy: latestData.fuel_rate_proxy,
        co2_g_per_hour_illustrative:
          latestData.co2_g_per_hour_illustrative,
        co2_g_per_km_illustrative:
          latestData.co2_g_per_km_illustrative,
        is_anomaly: latestData.is_anomaly,
        risk_level: latestData.risk_level,
        timestamp: latestData.timestamp
      };

      setVehicle(updatedVehicle);
      setCo2(updatedVehicle.co2_g_per_km_illustrative);
      setRisk(updatedVehicle.risk_level);

      setLastUpdated(
        latestData.timestamp
          ? new Date(latestData.timestamp).toLocaleString()
          : new Date().toLocaleString()
      );



    } catch (error) {
      console.log("API Error:", error);
      alert("Unable to load vehicle data. Please try again.");

    } finally {
      setLoading(false);
    }
  };
  useEffect(() => {
    getVehicleData();
  }, []);


  const redeemReward = (points, rewardName) => {
    if (greenPoints >= points) {
      setGreenPoints((prevPoints) => prevPoints - points);
      setRewardMessage(`${rewardName} redeemed successfully!`);
    } else {
      setRewardMessage("Not enough Green Points!");
    }
  };


  const weeklyDays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
  const today = new Date();

  const startOfWeek = new Date(today);
  startOfWeek.setHours(0, 0, 0, 0);
  startOfWeek.setDate(today.getDate() - ((today.getDay() + 6) % 7));

  const endOfWeek = new Date(startOfWeek);
  endOfWeek.setDate(startOfWeek.getDate() + 7);

  const weeklyData = weeklyDays.map((day, index) => {
    const dayRecords = vehicleRecords.filter((record) => {
      const date = new Date(record.timestamp);
      return (
        date >= startOfWeek &&
        date < endOfWeek &&
        date.getDay() === (index + 1) % 7
      );
    });

    const average = dayRecords.length
      ? dayRecords.reduce(
        (sum, record) => sum + Number(record.co2_g_per_km_illustrative || 0),
        0
      ) / dayRecords.length
      : 0;

    return { day, average };
  });
  const maxWeeklyAverage = Math.max(
    ...weeklyData.map((item) => item.average),
    1
  );
  return (
    <>
      {activeTab === "home" && (
        <HomePage
          co2={co2}
          risk={risk}
          greenPoints={greenPoints}
        />
      )}

      {activeTab === "analytics" && (
        <Analytics
          vehicle={vehicle}
          weeklyData={weeklyData}
          maxWeeklyAverage={maxWeeklyAverage}
          loading={loading}
          lastUpdated={lastUpdated}
          getVehicleData={getVehicleData}
        />
      )}

      {activeTab === "leaderboard" && (
        <Leaderboard />
      )}

      {activeTab === "rewards" && (
        <Rewards
          greenPoints={greenPoints}
          rewardMessage={rewardMessage}
          redeemReward={redeemReward}
        />
      )}

      {activeTab === "profile" && (
        <Profile
          profileName={profileName}
          vehicleName={vehicleName}
          isEditingProfile={isEditingProfile}
          setProfileName={setProfileName}
          setVehicleName={setVehicleName}
          setIsEditingProfile={setIsEditingProfile}
          saveProfile={() => {
            localStorage.setItem(
              "ecodriveProfile",
              JSON.stringify({ profileName, vehicleName })
            );
            setIsEditingProfile(false);
          }}
        />
      )}

      <nav className="bottom-nav">
        <div
          className={`nav-item ${activeTab === "home" ? "active" : ""}`}
          onClick={() => setActiveTab("home")}
        >
          <Home size={23} />
          <span>Home</span>
        </div>

        <div
          className={`nav-item ${activeTab === "analytics" ? "active" : ""}`}
          onClick={() => setActiveTab("analytics")}
        >
          <ChartNoAxesColumnIncreasing size={23} />
          <span>Analytics</span>
        </div>

        <div
          className={`nav-item ${activeTab === "leaderboard" ? "active" : ""}`}
          onClick={() => setActiveTab("leaderboard")}
        >
          <Trophy size={23} />
          <span>Leaderboard</span>
        </div>

        <div
          className={`nav-item ${activeTab === "rewards" ? "active" : ""}`}
          onClick={() => setActiveTab("rewards")}
        >
          <Gift size={23} />
          <span>Rewards</span>
        </div>

        <div
          className={`nav-item ${activeTab === "profile" ? "active" : ""}`}
          onClick={() => setActiveTab("profile")}
        >
          <UserRound size={23} />
          <span>Profile</span>
        </div>
      </nav>
    </>
  );
}
export default App;