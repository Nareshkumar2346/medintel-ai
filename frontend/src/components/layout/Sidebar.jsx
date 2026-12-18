import {
  Box,
  Drawer,
  List,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Typography,
  IconButton,
  Tooltip,
  Divider,
  Chip,
} from "@mui/material";

import DashboardIcon from "@mui/icons-material/Dashboard";
import MedicationIcon from "@mui/icons-material/Medication";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import ChatIcon from "@mui/icons-material/Chat";
import FolderSpecialIcon from "@mui/icons-material/FolderSpecial";
import HealthAndSafetyIcon from "@mui/icons-material/HealthAndSafety";
import HistoryIcon from "@mui/icons-material/History";
import PersonIcon from "@mui/icons-material/Person";
import ChevronLeftIcon from "@mui/icons-material/ChevronLeft";
import ChevronRightIcon from "@mui/icons-material/ChevronRight";
import LocalHospitalIcon from "@mui/icons-material/LocalHospital";
import AdminPanelSettingsIcon from "@mui/icons-material/AdminPanelSettings";
import PeopleIcon from "@mui/icons-material/People";
import MonitorHeartIcon from "@mui/icons-material/MonitorHeart";
import DvrIcon from "@mui/icons-material/Dvr";

import { useLocation, useNavigate } from "react-router-dom";
import { useSelector } from "react-redux";

export function Sidebar({ collapsed, onToggleCollapse, mobileOpen, onMobileClose, drawerWidth }) {
  const navigate = useNavigate();
  const location = useLocation();

  const { user } = useSelector((state) => state.auth);
  const currentRole = user?.role || localStorage.getItem("role") || "USER";
  const isAdmin = currentRole === "ADMIN";

  const userItems = [
    { title: "Dashboard", path: "/dashboard", icon: <DashboardIcon /> },
    { title: "Medication Search", path: "/drugs", icon: <MedicationIcon /> },
    { title: "Interaction Checker", path: "/interactions", icon: <CompareArrowsIcon /> },
    { title: "MedIntel AI Assistant", path: "/chat", icon: <ChatIcon /> },
    { title: "MedIntel AI Analysis", path: "/ai", icon: <SmartToyIcon /> },
    { title: "My Medications", path: "/cabinet", icon: <FolderSpecialIcon /> },
    { title: "Safety Center", path: "/safety", icon: <HealthAndSafetyIcon /> },
    { title: "Medication History", path: "/history", icon: <HistoryIcon /> },
    { title: "Profile & Security", path: "/profile", icon: <PersonIcon /> },
  ];

  const adminItems = [
    { title: "Admin Overview", path: "/admin", icon: <AdminPanelSettingsIcon /> },
    { title: "User Management", path: "/admin/users", icon: <PeopleIcon /> },
    { title: "Drug Management", path: "/admin/drugs", icon: <MedicationIcon /> },
    { title: "AI Monitoring", path: "/admin/ai", icon: <SmartToyIcon /> },
    { title: "System Health", path: "/admin/system", icon: <MonitorHeartIcon /> },
    { title: "Audit Logs", path: "/admin/audit", icon: <DvrIcon /> },
    { title: "My Profile", path: "/profile", icon: <PersonIcon /> },
  ];

  const items = isAdmin ? adminItems : userItems;

  const drawerContent = (
    <Box sx={{ height: "100%", display: "flex", flexDirection: "column", bgcolor: "background.paper", borderRight: "1px solid", borderColor: "divider" }}>
      {/* BRAND HEADER */}
      <Box sx={{ p: 2.5, display: "flex", alignItems: "center", justifyContent: collapsed ? "center" : "space-between" }}>
        <Box
          sx={{ display: "flex", alignItems: "center", cursor: "pointer" }}
          onClick={() => navigate(isAdmin ? "/admin" : "/dashboard")}
        >
          <LocalHospitalIcon color="primary" sx={{ fontSize: 32, mr: collapsed ? 0 : 1.5 }} />
          {!collapsed && (
            <Box>
              <Typography variant="h6" fontWeight="bold" color="primary" sx={{ lineHeight: 1.1, letterSpacing: -0.5 }}>
                MEDINTEL<span style={{ color: "#8b5cf6" }}>.AI</span>
              </Typography>
              <Typography variant="caption" color="text.secondary" fontWeight="600">
                {isAdmin ? "Admin Console" : "Safety Assistant"}
              </Typography>
            </Box>
          )}
        </Box>

        {!collapsed && (
          <IconButton onClick={onToggleCollapse} size="small" sx={{ display: { xs: "none", md: "flex" } }}>
            <ChevronLeftIcon />
          </IconButton>
        )}
      </Box>

      <Divider />

      {/* NAVIGATION LIST */}
      <Box sx={{ flex: 1, overflowY: "auto", py: 1.5, px: collapsed ? 1 : 1.5 }}>
        {!collapsed && (
          <Typography variant="caption" color="text.secondary" fontWeight="700" sx={{ px: 2, py: 1, display: "block", textTransform: "uppercase" }}>
            {isAdmin ? "Administration" : "Main Navigation"}
          </Typography>
        )}

        <List disablePadding>
          {items.map((item) => {
            const isActive = location.pathname === item.path;

            const button = (
              <ListItemButton
                key={item.path}
                onClick={() => {
                  navigate(item.path);
                  if (mobileOpen) onMobileClose();
                }}
                sx={{
                  borderRadius: 2.5,
                  mb: 0.8,
                  py: 1.2,
                  px: collapsed ? 1.5 : 2,
                  justifyContent: collapsed ? "center" : "initial",
                  bgcolor: isActive ? "primary.main" : "transparent",
                  color: isActive ? "primary.contrastText" : "text.primary",
                  "&:hover": {
                    bgcolor: isActive ? "primary.dark" : "action.hover",
                  },
                }}
              >
                <ListItemIcon
                  sx={{
                    minWidth: collapsed ? 0 : 40,
                    color: isActive ? "inherit" : "primary.main",
                    justifyContent: "center",
                  }}
                >
                  {item.icon}
                </ListItemIcon>
                {!collapsed && (
                  <ListItemText
                    primary={item.title}
                    primaryTypographyProps={{
                      fontWeight: isActive ? 700 : 500,
                      fontSize: "0.92rem",
                    }}
                  />
                )}
              </ListItemButton>
            );

            return collapsed ? (
              <Tooltip key={item.path} title={item.title} placement="right" arrow>
                {button}
              </Tooltip>
            ) : (
              button
            );
          })}
        </List>
      </Box>

      {/* BOTTOM FOOTER */}
      <Divider />
      <Box sx={{ p: 2, display: "flex", alignItems: "center", justifyContent: collapsed ? "center" : "space-between" }}>
        {collapsed ? (
          <IconButton onClick={onToggleCollapse} size="small">
            <ChevronRightIcon />
          </IconButton>
        ) : (
          <Box sx={{ display: "flex", alignItems: "center", width: "100%" }}>
            <Chip
              label={isAdmin ? "ROLE: ADMIN" : "ROLE: USER"}
              color={isAdmin ? "secondary" : "primary"}
              size="small"
              sx={{ fontWeight: "bold", width: "100%" }}
            />
          </Box>
        )}
      </Box>
    </Box>
  );

  return (
    <>
      {/* DESKTOP DRAWER */}
      <Drawer
        variant="permanent"
        sx={{
          display: { xs: "none", md: "block" },
          width: drawerWidth,
          flexShrink: 0,
          "& .MuiDrawer-paper": {
            width: drawerWidth,
            boxSizing: "border-box",
            transition: "width 0.2s ease",
          },
        }}
      >
        {drawerContent}
      </Drawer>

      {/* MOBILE DRAWER */}
      <Drawer
        variant="temporary"
        open={mobileOpen}
        onClose={onMobileClose}
        ModalProps={{ keepMounted: true }}
        sx={{
          display: { xs: "block", md: "none" },
          "& .MuiDrawer-paper": {
            width: 260,
            boxSizing: "border-box",
          },
        }}
      >
        {drawerContent}
      </Drawer>
    </>
  );
}
