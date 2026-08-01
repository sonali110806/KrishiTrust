import { useNavigate } from "react-router-dom";
import { useState } from "react";
import "../css/upload.css";
import API from "../services/api";


const navigate = useNavigate();

async function analyzeCrop() {
  try {
    const result = {
      crop: "Tomato",
      quality: "Grade A",
      confidence: "96%",
      marketPrice: "₹35/kg",
      suggestedPrice: "₹40/kg",
    };

    navigate("/result", {
      state: result,
    });
  } catch (error) {
    console.log(error);
  }
}

function Upload() {
  const [image, setImage] = useState(null);

  function handleImageChange(event) {
    const file = event.target.files[0];
    const navigate = useNavigate();

    if (file) {
      setImage(URL.createObjectURL(file));
    }
  }

  function removeImage() {
    setImage(null);
  }

  function analyzeCrop() {
    const result = {
        crop: "Tomato",
        quality: "Grade A",
        confidence: "96%",
        marketPrice: "₹35/kg",
        suggestedPrice: "₹40/kg"
    };
    navigate("/result", {
        state: result
    });
}
  
  return (
    <div className="upload-container">
      <h1>Upload Crop Image </h1>

      <div className="upload-box">
        <input
          type="file"
          accept="image/*"
          onChange={handleImageChange}
        />
        <p>Choose an image of your crop</p>

      </div>

      {image && (
        <div className="preview-section">
          <h2>Preview</h2>
          <img src={image} alt="Preview" className="preview-image" />
          <div className="buttons">

            <button className="remove-btn" onClick={removeImage}>
              Remove
            </button>

            <button className="analyze-btn" onClick={analyzeCrop}>
              Analyze Crop
            </button>

          </div>

        </div>
      )}

    </div>
  );
}

export default Upload;