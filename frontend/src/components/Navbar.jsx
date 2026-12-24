import { Link, useNavigate } from "react-router-dom";
import logo from "../assets/logo.png";
import "../css/navbar.css";

function Navbar() {
  const navigate = useNavigate();

  const isLoggedIn = Boolean(
    localStorage.getItem("access_token")
  );

  function handleLogout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user");

    navigate("/login");
    window.location.reload();
  }

  return (
    <header className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-brand">
          <img
            src={logo}
            alt="Krishi Trust logo"
            className="navbar-logo"
          />

          <span className="brand-name">
            Krishi Trust
          </span>
        </Link>

        <nav className="navbar-menu">
          <Link to="/" className="nav-link">
            Home
          </Link>

          <Link to="/about" className="nav-link">
            About
          </Link>

          {isLoggedIn ? (
            <>
              <Link to="/upload" className="nav-link">
                Upload
              </Link>

              <Link to="/history" className="nav-link">
                History
              </Link>

              <Link to="/dashboard" className="nav-link">
                Dashboard
              </Link>

              <Link to="/profile" className="nav-link">
                Profile
              </Link>

              <button
                type="button"
                className="logout-button"
                onClick={handleLogout}
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="nav-link">
                Login
              </Link>

              <Link to="/signup" className="signup-button">
                Sign Up
              </Link>
            </>
          )}
        </nav>
      </div>
    </header>
  );
}

export default Navbar;