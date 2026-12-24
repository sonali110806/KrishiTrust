import "../css/dashboard.css";
import { useEffect, useState } from "react";
import API from "../services/api";

function Dashboard() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchDashboard() {
      try {
        const response = await API.get("/dashboard");

        console.log("DASHBOARD RESPONSE:", response.data);

        setData(response.data);

      } catch (error) {
        console.error("Dashboard error:", error);

        setError(
          error.response?.data?.detail ||
          "Failed to load dashboard."
        );

      } finally {
        setLoading(false);
      }
    }

    fetchDashboard();
  }, []);

  if (loading) {
    return (
      <div className="page-message">
        Loading dashboard...
      </div>
    );
  }

  if (error) {
    return (
      <div className="page-message error-message">
        {error}
      </div>
    );
  }

  if (!data) {
    return (
      <div className="page-message">
        No dashboard data available.
      </div>
    );
  }

  return (
    <div className="dashboard-container">

      <div className="dashboard-header">

        <span className="dashboard-badge">
          KRISHI TRUST DASHBOARD
        </span>

        <h1>
          Welcome, {data.user_name || "Farmer"} 🌱
        </h1>

        <p>
          Here's an overview of your crop analysis activity.
        </p>

      </div>

      <div className="dashboard-cards">

        <div className="dashboard-card">

          <div className="dashboard-icon">
            📊
          </div>

          <span>
            Total Uploads
          </span>

          <h2>
            {data.total_uploads ?? 0}
          </h2>

          <p>
            Crop analyses completed
          </p>

        </div>

        <div className="dashboard-card">

          <div className="dashboard-icon">
            💰
          </div>

          <span>
            Average Suggested Price
          </span>

          <h2>
            ₹{data.average_price ?? 0}
          </h2>

          <p>
            Average fair price per kg
          </p>

        </div>

        <div className="dashboard-card">

          <div className="dashboard-icon">
            🌾
          </div>

          <span>
            Most Analyzed Crop
          </span>

          <h2>
            {data.top_crop || "No data"}
          </h2>

          <p>
            Your most analyzed crop
          </p>

        </div>

        <div className="dashboard-card">

          <div className="dashboard-icon">
            👨‍🌾
          </div>

          <span>
            Total Farmers
          </span>

          <h2>
            {data.total_farmers ?? 0}
          </h2>

          <p>
            Farmers using Krishi Trust
          </p>

        </div>

      </div>

    </div>
  );
}

export default Dashboard;