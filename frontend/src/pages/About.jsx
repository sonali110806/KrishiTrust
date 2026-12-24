import React from "react";
import "../css/About.css";

function About() {
  return (
    <div className="about-page">
      <section className="about-hero">
        <div className="about-hero-content">
          <span className="about-badge">ABOUT KRISHI TRUST</span>

          <h1>
            Fair prices.
            <br />
            Better decisions.
            <br />
            Stronger farmers.
          </h1>

          <p>
            KrishiTrust is an AI-powered crop quality analysis and fair
            pricing platform designed to help farmers make informed
            selling decisions.
          </p>
        </div>
      </section>

      <section className="about-section">
        <div className="about-section-heading">
          <span className="about-label">OUR MISSION</span>

          <h2>Technology that supports farmers</h2>

          <p>
            We combine artificial intelligence, crop-quality analysis,
            and market-price information to make agricultural selling
            more transparent and accessible.
          </p>
        </div>

        <div className="about-features">
          <div className="about-feature-card">
            <div className="about-feature-icon">01</div>
            <h3>AI Crop Analysis</h3>
            <p>
              Upload a crop image and receive an estimated crop name,
              quality grade, and confidence score.
            </p>
          </div>

          <div className="about-feature-card">
            <div className="about-feature-icon">02</div>
            <h3>Fair Price Guidance</h3>
            <p>
              Compare market prices with a suggested selling price to
              support better negotiation decisions.
            </p>
          </div>

          <div className="about-feature-card">
            <div className="about-feature-icon">03</div>
            <h3>Analysis History</h3>
            <p>
              Save previous crop analyses and review your results
              whenever you need them.
            </p>
          </div>
        </div>
      </section>

      <section className="about-cta">
        <h2>Make every crop decision with confidence.</h2>

        <p>
          KrishiTrust helps connect crop quality, market information,
          and fair pricing in one simple platform.
        </p>
      </section>
    </div>
  );
}

export default About;