import "../css/home.css";
import { Link } from "react-router-dom";
import farmer from "../assets/farmer.png";

function Home() {
  return (
    <div className="home">

      <section className="hero">

        <div className="hero-left">

          <h1>
            AI Powered <span>Crop Quality</span> Assessment
          </h1>

          <p>
            Upload your crop images and let AI analyze quality,
            estimate fair market prices, and generate a Produce Passport.
          </p>

          <Link to="/upload">
            <button className="upload-btn">
              Upload Crop
            </button>
          </Link>

        </div>

        <div className="hero-right">

        <img src={farmer} alt="Farmer" />
         
        </div>

      </section>

      <section className="features">

  <h2>Our Features</h2>

  <div className="feature-container">

    <div className="feature-card">

      <div className="icon">📷</div>

      <h3>AI Crop Analysis</h3>

      <p>
        Upload crop images and let AI analyze freshness,
        defects, and overall quality.
      </p>

    </div>

    <div className="feature-card">

      <div className="icon">💰</div>

      <h3>Fair Price Suggestion</h3>

      <p>
        Get fair market price recommendations based on
        crop quality and mandi rates.
      </p>

    </div>

    <div className="feature-card">

      <div className="icon">📱</div>

      <h3>Produce Passport</h3>

      <p>
        Generate a QR code that stores crop quality,
        pricing, and authenticity information.
      </p>

    </div>

  </div>

</section>

<section className="workflow">

  <h2>How Krishi Trust Works</h2>

  <div className="workflow-container">

    <div className="step">
      <div className="step-number">1</div>
      <h3>Upload Image</h3>
      <p>Farmer uploads the crop image.</p>
    </div>

    <div className="arrow">→</div>

    <div className="step">
      <div className="step-number">2</div>
      <h3>AI Analysis</h3>
      <p>AI checks quality, freshness, and defects.</p>
    </div>

    <div className="arrow">→</div>

    <div className="step">
      <div className="step-number">3</div>
      <h3>Fair Price</h3>
      <p>System suggests the market price.</p>
    </div>

    <div className="arrow">→</div>

    <div className="step">
      <div className="step-number">4</div>
      <h3>QR Passport</h3>
      <p>Generate a QR-based produce passport.</p>
    </div>

  </div>

</section>

    </div>

    
  );
}

export default Home;