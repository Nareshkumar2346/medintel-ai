import { useState } from "react";
import {
  AppBar,
  Toolbar,
  IconButton,
  Typography,
  Box,
  InputBase,
  Chip,
  Avatar,
  Menu,
  MenuItem,
  Popover,
  List,
  ListItem,
  ListItemText,
  Badge,
  Tooltip,
  Divider,
} from "@mui/material";

import MenuIcon from "@mui/icons-material/Menu";
import SearchIcon from "@mui/icons-material/Search";
import DarkModeIcon from "@mui/icons-material/DarkMode";
import LightModeIcon from "@mui/icons-material/LightMode";
import NotificationsIcon from "@mui/icons-material/Notifications";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import PersonIcon from "@mui/icons-material/Person";
import LogoutIcon from "@mui/icons-material/Logout";

import { useColorMode } from "../../context/ColorModeContext";
import { useDispatch, useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";
import { logout } from "../../redux/slices/authSlice";

export function TopHeader({ onMobileToggle, onOpenCommandPalette }) {
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const { mode, toggleColorMode } = useColorMode();

  const { user } = useSelector((state) => state.auth);
  const currentRole = user?.role || localStorage.getItem("role") || "USER";
  const userEmail = user?.email || localStorage.getItem("email") || "User";
  const isAdmin = currentRole === "ADMIN";

  // Menu states
  const [anchorElUser, setAnchorElUser] = useState(null);
  const [anchorElNotify, setAnchorElNotify] = useState(null);

  const notifications = [
    { id: 1, title: "MedIntel AI Online", time: "Just now", type: "system" },
    { id: 2, title: "Database Verified", time: "10m ago", type: "info" },
    { id: 3, title: "Medication Safety Tip", time: "1h ago", type: "safety" },
  ];

  const handleOpenUserMenu = (event) => setAnchorElUser(event.currentTarget);
  const handleCloseUserMenu = () => setAnchorElUser(null);

  const handleOpenNotify = (event) => setAnchorElNotify(event.currentTarget);
  const handleCloseNotify = () => setAnchorElNotify(null);

  const handleLogout = () => {
    handleCloseUserMenu();
    localStorage.removeItem("token");
    localStorage.removeItem("email");
    localStorage.removeItem("role");
    dispatch(logout());
    navigate("/login");
  };

  return (
    <AppBar
      position="sticky"
      color="inherit"
      elevation={0}
      sx={{
        borderBottom: "1px solid",
        borderColor: "divider",
        bgcolor: "background.paper",
        zIndex: (theme) => theme.zIndex.drawer - 1,
      }}
    >
      <Toolbar sx={{ justifyContent: "space-between", py: 0.5 }}>
        {/* LEFT SECTION */}
        <Box sx={{ display: "flex", alignItems: "center", gap: 1 }}>
          <IconButton onClick={onMobileToggle} sx={{ display: { xs: "flex", md: "none" } }}>
            <MenuIcon />
          </IconButton>

          {/* GLOBAL SEARCH TRIGGER */}
          <Box
            onClick={onOpenCommandPalette}
            sx={{
              display: "flex",
              alignItems: "center",
              bgcolor: "background.subtle",
              px: 2,
              py: 0.8,
              borderRadius: 3,
              cursor: "pointer",
              width: { xs: 180, sm: 300, md: 380 },
              border: "1px solid transparent",
              transition: "all 0.2s",
              "&:hover": { borderColor: "primary.main" },
            }}
          >
            <SearchIcon color="action" sx={{ mr: 1, fontSize: 20 }} />
            <InputBase
              placeholder="Search or press Ctrl + K..."
              disabled
              fullWidth
              sx={{ cursor: "pointer", fontSize: "0.9rem" }}
            />
            <Chip
              label="Ctrl K"
              size="small"
              sx={{ display: { xs: "none", sm: "inline-flex" }, fontSize: "0.7rem", height: 20 }}
            />
          </Box>
        </Box>

        {/* RIGHT SECTION */}
        <Box sx={{ display: "flex", alignItems: "center", gap: 1.5 }}>
          {/* AI STATUS PILL */}
          <Chip
            icon={<SmartToyIcon color="secondary" style={{ fontSize: 18 }} />}
            label="MedIntel AI Online"
            color="secondary"
            variant="outlined"
            size="small"
            sx={{ display: { xs: "none", sm: "inline-flex" }, fontWeight: "bold" }}
          />

          {/* THEME TOGGLE */}
          <Tooltip title={`Switch to ${mode === "light" ? "Dark" : "Light"} Mode`}>
            <IconButton onClick={toggleColorMode} color="inherit">
              {mode === "light" ? <DarkModeIcon /> : <LightModeIcon color="warning" />}
            </IconButton>
          </Tooltip>

          {/* NOTIFICATIONS BELL */}
          <Tooltip title="Notifications">
            <IconButton onClick={handleOpenNotify} color="inherit">
              <Badge badgeContent={notifications.length} color="primary">
                <NotificationsIcon />
              </Badge>
            </IconButton>
          </Tooltip>

          <Popover
            open={Boolean(anchorElNotify)}
            anchorEl={anchorElNotify}
            onClose={handleCloseNotify}
            anchorOrigin={{ vertical: "bottom", horizontal: "right" }}
            transformOrigin={{ vertical: "top", horizontal: "right" }}
            PaperProps={{ sx: { width: 320, p: 2, borderRadius: 3 } }}
          >
            <Typography variant="subtitle1" fontWeight="bold" gutterBottom>
              System Notifications
            </Typography>
            <Divider sx={{ mb: 1 }} />
            <List disablePadding>
              {notifications.map((n) => (
                <ListItem key={n.id} disablePadding sx={{ py: 1 }}>
                  <ListItemText
                    primary={<Typography variant="body2" fontWeight="600">{n.title}</Typography>}
                    secondary={<Typography variant="caption" color="text.secondary">{n.time}</Typography>}
                  />
                </ListItem>
              ))}
            </List>
          </Popover>

          <Divider orientation="vertical" flexItem sx={{ mx: 0.5 }} />

          {/* USER AVATAR & DROPDOWN */}
          <Box sx={{ display: "flex", alignItems: "center", cursor: "pointer" }} onClick={handleOpenUserMenu}>
            <Avatar
              sx={{
                bgcolor: isAdmin ? "secondary.main" : "primary.main",
                width: 38,
                height: 38,
                fontWeight: "bold",
                fontSize: "1rem",
              }}
            >
              {userEmail.charAt(0).toUpperCase()}
            </Avatar>

            <Box sx={{ ml: 1.5, display: { xs: "none", md: "block" } }}>
              <Typography variant="subtitle2" fontWeight="700" sx={{ lineHeight: 1.1 }}>
                {userEmail.split("@")[0]}
              </Typography>
              <Typography variant="caption" color="text.secondary" fontWeight="600">
                {isAdmin ? "Administrator" : "Patient"}
              </Typography>
            </Box>
          </Box>

          <Menu
            anchorEl={anchorElUser}
            open={Boolean(anchorElUser)}
            onClose={handleCloseUserMenu}
            anchorOrigin={{ vertical: "bottom", horizontal: "right" }}
            transformOrigin={{ vertical: "top", horizontal: "right" }}
            PaperProps={{ sx: { borderRadius: 3, width: 200, mt: 1 } }}
          >
            <MenuItem onClick={() => { handleCloseUserMenu(); navigate("/profile"); }}>
              <PersonIcon sx={{ mr: 1.5, color: "primary.main" }} />
              Profile & Account
            </MenuItem>

            <Divider />

            <MenuItem onClick={handleLogout} sx={{ color: "error.main" }}>
              <LogoutIcon sx={{ mr: 1.5 }} />
              Logout
            </MenuItem>
          </Menu>
        </Box>
      </Toolbar>
    </AppBar>
  );
}
