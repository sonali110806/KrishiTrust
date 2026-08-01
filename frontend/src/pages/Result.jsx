import { useLocation } from "react-router-dom";
import "../css/result.css";

function Result() {
    const location = useLocation();
    const result = location.state;
    return (
        <div className="result-container">
            <h1>Analysis Result </h1>
            <div className="result-card">
                <h2>{result.crop}</h2>
                <p>Quality: {result.quality}</p>
                <p>Confidence: {result.confidence}</p>
                <p>Market Price: {result.marketPrice}</p>
                <p>Suggested Price: {result.suggestedPrice}</p>
            </div>

        </div>
    );
}

export default Result;