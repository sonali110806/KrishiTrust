import { useNavigate } from "react-router-dom";
import { useState } from "react";
import "../css/upload.css";
import API from "../services/api";



async function analyzeCrop() {
  try {
    setLoading(true);
    const formData = new FormData();
    formData.append("file", selectedFile);
    const response = await API.post("/predict", formData);
   
    navigate("/result", {
      state: response.data,
    });

  } catch (error) {
    console.error(error);
    alert("Error while analyzing crop");
  } finally {
    setLoading(false);
  }
}

function Upload() {
  const navigate = useNavigate();
  const [image, setImage] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [loading, setLoading] = useState(false);

  function handleImageChange(event) {
    const file = event.target.files[0];
    if (file) {
      setSelectedFile(file);
      setImage(URL.createObjectURL(file));
    }
  }

  function removeImage() {
    setImage(null);
  }

  function analyzeCrop() {
    try{
      setLoading(true);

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
  } catch (error) {
      console.log(error);
  }finally {
      setLoading(false);
  }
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

          <button onClick={analyzeCrop} disabled={loading}>
                {loading ? "Analyzing..." : "Analyze Crop"}
          </button>
          </div>

        </div>
      )}

    </div>
  );
}

export default Upload;