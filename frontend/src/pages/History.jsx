import "../css/history.css";
import { useEffect, useState } from "react";
import API from "../services/api";

function History() {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      const response = await API.get("/history");

      console.log("History API response:", response.data);

      setHistory(response.data);
    } catch (error) {
      console.error("History error:", error);
      setError("Failed to load crop history");
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <h2>Loading history...</h2>;
  }

  if (error) {
    return <h2>{error}</h2>;
  }

  return (
    <div className="history-container">

      <h1>Crop Analysis History</h1>

      {history.length === 0 ? (
        <p>No crop analysis found.</p>
      ) : (
        history.map((item) => (
          <div className="history-card" key={item.id}>

            <h2>{item.crop}</h2>

            <p>
              <strong>Quality:</strong>{" "}
              {item.quality || "N/A"}
            </p>

            <p>
              <strong>Confidence:</strong>{" "}
              {item.confidence != null
                ? `${item.confidence}%`
                : "N/A"}
            </p>

            <p>
              <strong>Market Price:</strong>{" "}
              {item.market_price != null
                ? `₹${item.market_price}/kg`
                : "N/A"}
            </p>

            <p>
              <strong>Suggested Price:</strong>{" "}
              {item.suggested_price != null
                ? `₹${item.suggested_price}/kg`
                : "N/A"}
            </p>

            <hr />

          </div>
        ))
      )}

    </div>
  );
}

export default History;