import "../css/dashboard.css";
import { useEffect, useState } from "react";
import API from "../services/api";

function Dashboard() {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");


  useEffect(() => {
    const fetchDashboard = async () => {
      try {
        const response = await API.get("/dashboard");
        setData(response.data);
      } catch (error) {
        console.log(error);
      }
    }

    fetchDashboard();
  }, []);

  if (!data) {
    return <h2>Loading...</h2>;
  }

  return (
    <div className="dashboard-container">
      <h1>Dashboard </h1>

      <div className="cards">

        <div className="card">
          <h2>Total Uploads</h2>
          <p>{data.totalUploads}</p>
        </div>

        <div className="card">
          <h2>Average Price</h2>
          <p>{data.averagePrice}</p>
        </div>

        <div className="card">
          <h2>Top Crop</h2>
          <p>{data.topCrop}</p>
        </div>

        <div className="card">
          <h2>Total Farmers</h2>
          <p>{data.totalFarmers}</p>
        </div>

      </div>
    </div>
  );
}

export default Dashboard;