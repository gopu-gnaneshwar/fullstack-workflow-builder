import { Outlet } from "react-router-dom";
import Navbar from "../components/Navbar";

function AppLayout() {
  return (
    <div style={{ minHeight: "100vh", display: "flex", flexDirection: "column" }}>
      <Navbar />
      <main
        style={{
          flex: 1,
          padding: "24px",
          backgroundColor: "#f9fafb",
        }}
      >
        <Outlet />
      </main>
    </div>
  );
}

export default AppLayout;
