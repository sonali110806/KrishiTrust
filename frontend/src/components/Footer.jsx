import "../css/footer.css";

function Footer() {
  return (
    <footer className="footer">

      <div className="footer-section">

        <h2>🌾 Krishi Trust</h2>

        <p>
          AI-powered crop quality analysis and fair pricing platform for farmers.
        </p>

      </div>

      <div className="footer-section">

        <h3>Quick Links</h3>

        <ul>
          <li>Home</li>
          <li>Upload</li>
          <li>History</li>
          <li>About</li>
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