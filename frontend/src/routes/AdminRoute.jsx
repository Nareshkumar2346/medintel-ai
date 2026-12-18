import { Navigate, Outlet } from "react-router-dom";

function AdminRoute() {

  const token = localStorage.getItem("token");
  const role = localStorage.getItem("role");

  // Not logged in
  if (!token) {
    return <Navigate to="/login" replace />;
  }

  // Logged in but not ADMIN
  if (role !== "ADMIN") {
    return <Navigate to="/dashboard" replace />;
  }

  // ADMIN
  return <Outlet />;
}

export default AdminRoute;