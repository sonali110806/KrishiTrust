import "../css/profile.css";
import { useEffect, useState } from "react";
import API from "../services/api";

function Profile() {
  const [user, setUser] = useState(null);
  const [uploadCount, setUploadCount] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchProfile() {
      try {
        const [profileResponse, historyResponse] =
          await Promise.all([
            API.get("/me"),
            API.get("/history"),
          ]);

        setUser(profileResponse.data);
        setUploadCount(historyResponse.data.length);
      } catch (error) {
        console.error("Profile error:", error);

        setError(
          error.response?.data?.detail ||
            "Failed to load profile."
        );
      } finally {
        setLoading(false);
      }
    }

    fetchProfile();
  }, []);

  if (loading) {
    return <h2>Loading profile...</h2>;
  }

  if (error) {
    return <h2>{error}</h2>;
  }

  return (
    <div className="profile-container">
      <h1>My Profile 👤</h1>

      <div className="profile-card">
        <h2>{user.name}</h2>

        <p>
          <strong>Email:</strong> {user.email}
        </p>

        <p>
          <strong>User ID:</strong> {user.id}
        </p>

        <p>
          <strong>Total Uploads:</strong> {uploadCount}
        </p>
      </div>
    </div>
  );
}

export default Profile;