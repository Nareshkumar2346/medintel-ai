import {
  AppBar,
  Box,
  Button,
  Chip,
  Toolbar,
  Typography,
} from "@mui/material";

import LocalHospitalIcon from "@mui/icons-material/LocalHospital";
import AdminPanelSettingsIcon from "@mui/icons-material/AdminPanelSettings";

import { useDispatch, useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";

import { logout } from "../../redux/slices/authSlice";

function Navbar() {
  const dispatch = useDispatch();
  const navigate = useNavigate();

  const { user } = useSelector((state) => state.auth);
  const currentRole = user?.role || localStorage.getItem("role") || "USER";
  const isAdmin = currentRole === "ADMIN";

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("email");
    localStorage.removeItem("role");
    dispatch(logout());
    navigate("/login");
  };

  return (
    <AppBar position="static" sx={{ bgcolor: "#0f172a" }}>
      <Toolbar sx={{ maxWidth: 1400, width: "100%", mx: "auto" }}>
        <Box
          sx={{
            display: "flex",
            alignItems: "center",
            flexGrow: 1,
            cursor: "pointer",
          }}
          onClick={() => navigate(isAdmin ? "/admin" : "/dashboard")}
        >
          <LocalHospitalIcon color="primary" sx={{ mr: 1, fontSize: 30 }} />
          <Typography variant="h6" fontWeight="bold" sx={{ letterSpacing: 0.5 }}>
            MEDINTEL<span style={{ color: "#38bdf8" }}>.AI</span>
          </Typography>

          <Chip
            icon={isAdmin ? <AdminPanelSettingsIcon style={{ color: "#fff" }} /> : undefined}
            label={isAdmin ? "ADMIN" : "SAFETY ASSISTANT"}
            color={isAdmin ? "secondary" : "info"}
            size="small"
            sx={{ ml: 2, fontWeight: "bold", fontSize: "0.75rem" }}
          />
        </Box>

        <Box sx={{ display: "flex", gap: 1 }}>
          {isAdmin ? (
            <>
              <Button color="inherit" onClick={() => navigate("/admin")}>
                Admin Dashboard
              </Button>
              <Button color="inherit" onClick={() => navigate("/admin/users")}>
                Users
              </Button>
              <Button color="inherit" onClick={() => navigate("/admin/drugs")}>
                Drugs
              </Button>
            </>
          ) : (
            <>
              <Button color="inherit" onClick={() => navigate("/dashboard")}>
                Dashboard
              </Button>
              <Button color="inherit" onClick={() => navigate("/drugs")}>
                Drugs
              </Button>
              <Button color="inherit" onClick={() => navigate("/interactions")}>
                Interactions
              </Button>
              <Button color="inherit" onClick={() => navigate("/ai")}>
                AI Assistant
              </Button>
            </>
          )}

          <Button color="inherit" onClick={() => navigate("/profile")}>
            Profile
          </Button>

          <Button color="error" variant="outlined" size="small" onClick={handleLogout} sx={{ ml: 1 }}>
            Logout
          </Button>
        </Box>
      </Toolbar>
    </AppBar>
  );
}

export default Navbar;