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

  async function fetchHistory() {
    try {
      const response = await API.get("/history");

      console.log("HISTORY RESPONSE:", response.data);

      setHistory(response.data);

    } catch (error) {
      console.error("History error:", error);

      setError(
        error.response?.data?.detail ||
        "Failed to load crop history"
      );

    } finally {
      setLoading(false);
    }
  }

  if (loading) {
    return (
      <div className="page-message">
        Loading history...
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

  return (
    <div className="history-container">

      <div className="history-header">

        <span className="history-badge">
          YOUR RECORDS
        </span>

        <h1>
          Crop Analysis History
        </h1>

        <p>
          Review your previous crop quality and pricing analyses.
        </p>

      </div>

      {history.length === 0 ? (

        <div className="empty-history">

          <div>🌾</div>

          <h2>
            No crop analysis found
          </h2>

          <p>
            Upload your first crop image to see results here.
          </p>

        </div>

      ) : (

        <div className="history-list">

          {history.map((item) => (

            <div
              className="history-card"
              key={item.id}
            >

              <div className="history-card-top">

                <div>

                  <span className="history-label">
                    CROP ANALYSIS
                  </span>

                  <h2>
                    {item.crop_name || "Unknown Crop"}
                  </h2>

                </div>

                <div className="history-date">
                  {item.created_at
                    ? new Date(item.created_at).toLocaleString("en-IN", {
                        day: "2-digit",
                        month: "short",
                        year: "numeric",
                        hour: "2-digit",
                        minute: "2-digit",
                        hour12: true,
                      })
                    : "Date unavailable"}
                </div>

              </div>

              <div className="history-details">

                <div>
                  <span>Quality</span>
                  <strong>
                    {item.quality || "N/A"}
                  </strong>
                </div>

                <div>
                  <span>Confidence</span>
                  <strong>
                    {item.confidence != null
                      ? `${item.confidence}%`
                      : "N/A"}
                  </strong>
                </div>

                <div>
                  <span>Market Price</span>
                  <strong>
                    {item.market_price != null
                      ? `₹${item.market_price}/kg`
                      : "N/A"}
                  </strong>
                </div>

                <div>
                  <span>Suggested Price</span>
                  <strong>
                    {item.suggested_price != null
                      ? `₹${item.suggested_price}/kg`
                      : "N/A"}
                  </strong>
                </div>

              </div>

            </div>

          ))}

        </div>

      )}

    </div>
  );
}

export default History;