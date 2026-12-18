import { Box, IconButton, Tooltip } from "@mui/material";
import { Outlet } from "react-router-dom";
import DarkModeIcon from "@mui/icons-material/DarkMode";
import LightModeIcon from "@mui/icons-material/LightMode";
import { useColorMode } from "../context/ColorModeContext";

function AuthLayout() {
  const { mode, toggleColorMode } = useColorMode();

  return (
    <Box
      sx={{
        minHeight: "100vh",
        width: "100%",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        bgcolor: "background.default",
        p: { xs: 2, sm: 3 },
        boxSizing: "border-box",
        position: "relative",
      }}
    >
      <Box sx={{ position: "absolute", top: 16, right: 16 }}>
        <Tooltip title={`Switch to ${mode === "light" ? "Dark" : "Light"} Mode`}>
          <IconButton onClick={toggleColorMode} color="inherit" aria-label="Toggle theme">
            {mode === "light" ? <DarkModeIcon /> : <LightModeIcon color="warning" />}
          </IconButton>
        </Tooltip>
      </Box>
      <Outlet />
    </Box>
  );
}

export default AuthLayout;
