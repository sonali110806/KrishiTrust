import { useState } from "react";
import { useNavigate } from "react-router-dom";

import "../css/upload.css";
import API from "../services/api";

function Upload() {
  const navigate = useNavigate();

  const [image, setImage] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);

  const [marketName, setMarketName] = useState("Pune");

  const [loading, setLoading] = useState(false);

  function handleImageChange(event) {
    const file = event.target.files[0];

    if (!file) {
      return;
    }

    setSelectedFile(file);
    setImage(URL.createObjectURL(file));
  }

  function removeImage() {
    setImage(null);
    setSelectedFile(null);
  }

  async function analyzeCrop() {
    if (!selectedFile) {
      alert("Please select an image first");
      return;
    }

    try {
      setLoading(true);

      const formData = new FormData();

      formData.append("file", selectedFile);
      formData.append("market_name", marketName);

      console.log("Sending file:", selectedFile);
      console.log("Selected market:", marketName);

      const response = await API.post(
        "/predict",
        formData
      );

      console.log(
        "BACKEND RESPONSE:",
        response.data
      );

      navigate("/result", {
        state: response.data,
      });

    } catch (error) {

      console.error(
        "Prediction error:",
        error
      );

      if (error.response) {

        console.error(
          "Status:",
          error.response.status
        );

        console.error(
          "Data:",
          error.response.data
        );

        const detail =
          error.response.data?.detail;

        if (typeof detail === "string") {
          alert(detail);

        } else if (detail) {
          alert(
            JSON.stringify(
              detail,
              null,
              2
            )
          );

        } else {
          alert(
            `Prediction failed. Server returned ${error.response.status}`
          );
        }

      } else if (error.request) {

        alert(
          "Backend server is not responding."
        );

      } else {

        alert(
          error.message ||
          "Prediction failed"
        );
      }

    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="upload-container">

      <h1>
        Upload Crop Image
      </h1>

      <div className="upload-box">

        <input
          type="file"
          accept="image/*"
          onChange={handleImageChange}
        />

        <p>
          Choose an image of your crop
        </p>

        <div className="market-selection">

        <label htmlFor="market">
          Select Market
        </label>

        <select
          id="market"
          value={marketName}
          onChange={(e) => setMarketName(e.target.value)}
          disabled={loading}
        >
          <option value="Pune">Pune</option>
          <option value="Mumbai">Mumbai</option>
        </select>

        <small>
          Market prices are currently available for Pune and Mumbai.
        </small>

      </div>

      </div>

      {image && (

        <div className="preview-section">

          <h2>
            Preview
          </h2>

          <img
            src={image}
            alt="Crop Preview"
            className="preview-image"
          />

          <div className="buttons">

            <button
              className="remove-btn"
              onClick={removeImage}
              disabled={loading}
            >
              Remove
            </button>

            <button
              className="analyze-btn"
              onClick={analyzeCrop}
              disabled={loading}
            >
              {loading
                ? "Analyzing..."
                : "Analyze Crop"}
            </button>

          </div>

        </div>

      )}

    </div>
  );
}

export default Upload;