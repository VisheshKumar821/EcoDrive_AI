import { UserRound, Car, Pencil, Save } from "lucide-react";

function Profile({
  profileName,
  vehicleName,
  isEditingProfile,
  setProfileName,
  setVehicleName,
  setIsEditingProfile,
  saveProfile
}) {
  return (
    <div className="app">
      <div className="profile-container">
      <h2 style={{ color: "#5C3520" }}>
        My Profile
      </h2>

      <section className="profile">
        <UserRound size={40} color="#176b3a" />

        {isEditingProfile ? (
          <>
            <input
              value={profileName}
              onChange={(e) => setProfileName(e.target.value)}
              placeholder="Enter your name"
            />

            <input
              value={vehicleName}
              onChange={(e) => setVehicleName(e.target.value)}
              placeholder="Enter vehicle name"
            />

            <button onClick={saveProfile}>
              <Save size={16} /> Save Profile
            </button>
          </>
        ) : (
          <>
            <h3 style={{ color: "#0c0601" }}>
              {profileName}
            </h3>

            <p style={{ color: "#1a0d04" }}>
              EcoDrive Member
            </p>

            <button onClick={() => setIsEditingProfile(true)}>
              <Pencil size={16} /> Edit Profile
            </button>
          </>
        )}
      </section>
      
    

      <section
        className="vehicle"
        style={{ backgroundColor: "#a6eb92" }}
      >
        <h3 style={{ color: "#8B5E3C" }}>
          <Car size={22} /> My Vehicles
        </h3>

        <div className="analytics-card"
        style={{backgroundColor:"#d7face"}}>
          <h4 style={{ color: "#4e2304" }}>
            {vehicleName || "My Vehicle"}
          </h4>
          <p>Connected Vehicle</p>
        </div>
      </section>
    </div>
    </div>
  );
}

export default Profile;