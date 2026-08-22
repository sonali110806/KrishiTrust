import "../css/profile.css";

function Profile() {
  const user = {
    name: "Sonali",
    email: "sonali@gmail.com",
    uploads: 25,
  };

  return (
    <div className="profile-container">

      <h1>Profile 👤</h1>

      <div className="profile-card">
        <h2>{user.name}</h2>

        <p>Email: {user.email}</p>

        <p>Total Uploads: {user.uploads}</p>
      </div>

    </div>
  );
}

export default Profile;