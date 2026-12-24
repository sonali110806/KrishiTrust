import { useLocation, useNavigate } from "react-router-dom";
import API from "../services/api";
import "../css/result.css";

function Result() {
  const location = useLocation();
  const navigate = useNavigate();

  const state = location.state;
  const result = state?.result || state;

  if (!result) {
    return (
      <div className="result-page empty-result">
        <h2>No crop analysis found</h2>

        <button onClick={() => navigate("/upload")}>
          Go to Upload
        </button>
      </div>
    );
  }

  return (
    <div className="result-page">

      <div className="result-header">
        <span className="result-badge">
          AI ANALYSIS COMPLETED
        </span>

        <h1>Crop Analysis Result</h1>

        <p>
          Your crop has been analyzed using artificial intelligence.
        </p>
      </div>

      <div className="result-card">

        <div className="result-main">

          <div className="crop-icon">
            🌱
          </div>

          <h2>
            {result.crop_name || "Unknown Crop"}
          </h2>

          <p className="result-description">
            Analysis summary for your uploaded crop image
          </p>

        </div>


        <div className="result-grid">

          <div className="result-item">
            <span>Quality Grade</span>

            <strong>
              {result.quality || "N/A"}
            </strong>
          </div>


          <div className="result-item">
            <span>AI Confidence</span>

            <strong>
              {result.confidence != null
                ? `${result.confidence}%`
                : "N/A"}
            </strong>
          </div>


          <div className="result-item">
            <span>Market Price</span>

            <strong>
              {result.market_price != null
                ? `₹${result.market_price}/kg`
                : "N/A"}
            </strong>
          </div>


          <div className="result-item highlighted">

            <span>
              Suggested Fair Price
            </span>

            <strong>
              {result.suggested_price != null
                ? `₹${result.suggested_price}/kg`
                : "N/A"}
            </strong>

          </div>

        </div>

      </div>

      <div className="market-info">

        <h2>
          Market Information
        </h2>


        <div className="result-row">

          <span>
            Market
          </span>

          <strong>
            {result.market_name || "N/A"}
          </strong>

        </div>


        <div className="result-row">

          <span>
            Market Price
          </span>

          <strong>
            {result.market_price != null
              ? `₹${result.market_price}/kg`
              : "N/A"}
          </strong>

        </div>


        <div className="result-row">

          <span>
            Suggested Price
          </span>

          <strong>
            {result.suggested_price != null
              ? `₹${result.suggested_price}/kg`
              : "N/A"}
          </strong>

        </div>


        <div className="result-row">

          <span>
            Price Source
          </span>

          <strong>
            {result.price_source || "N/A"}
          </strong>

        </div>


        <div className="result-row">

          <span>
            Price Date
          </span>

          <strong>
            {result.price_date || "N/A"}
          </strong>

        </div>

      </div>

      <div className="market-comparison">

        <h2>
          Market Comparison
        </h2>


        <div className="market-cards">

          <div className="market-card">

            <span>
              Pune
            </span>

            <strong>
              {result.pune_price != null
                ? `₹${result.pune_price}/kg`
                : "N/A"}
            </strong>

          </div>


          <div className="market-card">

            <span>
              Mumbai
            </span>

            <strong>
              {result.mumbai_price != null
                ? `₹${result.mumbai_price}/kg`
                : "N/A"}
            </strong>

          </div>

        </div>


        {result.best_market && (
          <div className="best-market">

            <h3>
              Best Market: {result.best_market}
            </h3>

            <p>
              Potential price advantage:{" "}
              {result.price_difference != null
                ? `₹${result.price_difference}/kg`
                : "N/A"}
            </p>

          </div>
        )}

      </div>

      {result.qr_url && (

        <div className="qr-section">

          <h2>
            Produce Verification QR
          </h2>

          <p>
            Scan this QR code to view the crop analysis record.
          </p>

          <img
            src={API.getUri({ url: result.qr_url })}
            alt="Produce Verification QR"
            className="qr-image"
          />

        </div>

      )}


      <div className="result-actions">

        <button
          className="primary-button"
          onClick={() => navigate("/upload")}
        >
          Analyze Another Crop
        </button>


        <button
          className="secondary-button"
          onClick={() => navigate("/history")}
        >
          View History
        </button>

      </div>

    </div>
  );
}

export default Result;