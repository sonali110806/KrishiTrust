import { useLocation , useNavigate } from "react-router-dom";
import "../css/result.css";

function Result() {
    const location = useLocation();
    const navigate = useNavigate();
    const result = location.state;
   

  if (!result) {
    return (
      <div>
        <h2>No analysis result found</h2>

        <button onClick={() => navigate("/upload")}>
          Go to Upload
        </button>
      </div>
    );
  }

  return (
    <div>

      <h1>Crop Analysis Result</h1>

      <div>

        <h2>Crop</h2>
        <p>{result.crop}</p>

        <h2>Quality</h2>
        <p>{result.quality}</p>

        <h2>Confidence</h2>
        <p>{result.confidence}%</p>

        <h2>Market Price</h2>
       <p>{result.market_price}</p>

        <h2>Suggested Price</h2>
        <p>₹{result.suggested_price}/kg</p>

      </div>

      <button
        onClick={() => navigate("/upload")}
      >
        Analyze Another Crop
      </button>

    </div>
  );
}

export default Result;