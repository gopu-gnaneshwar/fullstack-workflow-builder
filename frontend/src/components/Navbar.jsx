import { Link } from "react-router-dom";

function Navbar() {
  return (
    <nav
      style={{
        height: "56px",
        padding: "0 24px",
        display: "flex",
        alignItems: "center",
        gap: "24px",
        backgroundColor: "#111827",
        color: "#ffffff",
      }}
    >
      <strong>Workflow Builder</strong>

      <Link to="/" style={linkStyle}>
        Home
      </Link>
      <Link to="/dashboard" style={linkStyle}>
        Dashboard
      </Link>
      <Link to="/login" style={linkStyle}>
        Login
      </Link>
    </nav>
  );
}

const linkStyle = {
  color: "#ffffff",
  textDecoration: "none",
  fontSize: "14px",
};

export default Navbar;
