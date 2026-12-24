import "../css/footer.css";
import { Link } from "react-router-dom";

function Footer() {
  return (
    <footer className="footer">
      <div className="footer-section">
        <h2>🌾 Krishi Trust</h2>

        <p>
          AI-powered crop quality analysis and fair pricing
          platform for farmers.
        </p>
      </div>

      <div className="footer-section">
        <h3>Quick Links</h3>

        <ul>
          <li>
            <Link to="/">Home</Link>
          </li>
          <li>
            <Link to="/upload">Upload</Link>
          </li>
          <li>
            <Link to="/history">History</Link>
          </li>
          <li>
            <Link to="/about">About</Link>
          </li>
        </ul>
      </div>

      <div className="footer-section">
        <h3>Contact</h3>
        <p>Email: support@krishitrust.com</p>
      </div>
    </footer>
  );
}

export default Footer;