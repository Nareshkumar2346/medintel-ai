import { useState, useEffect } from "react";
import {
  Dialog,
  DialogContent,
  InputBase,
  Box,
  Typography,
  List,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Chip,
  Divider,
} from "@mui/material";

import SearchIcon from "@mui/icons-material/Search";
import DashboardIcon from "@mui/icons-material/Dashboard";
import MedicationIcon from "@mui/icons-material/Medication";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import FolderSpecialIcon from "@mui/icons-material/FolderSpecial";
import HealthAndSafetyIcon from "@mui/icons-material/HealthAndSafety";
import HistoryIcon from "@mui/icons-material/History";
import PersonIcon from "@mui/icons-material/Person";
import AdminPanelSettingsIcon from "@mui/icons-material/AdminPanelSettings";
import PeopleIcon from "@mui/icons-material/People";
import MonitorHeartIcon from "@mui/icons-material/MonitorHeart";
import AssessmentIcon from "@mui/icons-material/Assessment";
import DvrIcon from "@mui/icons-material/Dvr";

import { useNavigate } from "react-router-dom";
import { useSelector } from "react-redux";

export function CommandPalette({ open, onClose }) {
  const navigate = useNavigate();
  const { user } = useSelector((state) => state.auth);
  const currentRole = user?.role || localStorage.getItem("role") || "USER";
  const isAdmin = currentRole === "ADMIN";

  const [query, setQuery] = useState("");

  const commands = [
    { title: "Dashboard", path: isAdmin ? "/admin" : "/dashboard", icon: <DashboardIcon color="primary" />, category: "Core Navigation" },
    { title: "Medications Catalog", path: "/drugs", icon: <MedicationIcon color="success" />, category: "Core Navigation" },
    { title: "Drug Interaction Checker", path: "/interactions", icon: <CompareArrowsIcon color="warning" />, category: "Core Navigation" },
    { title: "Open MedIntel AI", path: "/ai", icon: <SmartToyIcon color="secondary" />, category: "Core Navigation" },
    { title: "My Medications Cabinet", path: "/cabinet", icon: <FolderSpecialIcon color="info" />, category: "Personal Care" },
    { title: "Medication Safety Center", path: "/safety", icon: <HealthAndSafetyIcon color="success" />, category: "Personal Care" },
    { title: "Medication & Query History", path: "/history", icon: <HistoryIcon color="action" />, category: "Personal Care" },
    { title: "My Profile & Security", path: "/profile", icon: <PersonIcon color="primary" />, category: "Personal Care" },
  ];

  const adminCommands = [
    { title: "Admin Control Dashboard", path: "/admin", icon: <AdminPanelSettingsIcon color="secondary" />, category: "Administration" },
    { title: "User Management", path: "/admin/users", icon: <PeopleIcon color="primary" />, category: "Administration" },
    { title: "Drug Master Management", path: "/admin/drugs", icon: <MedicationIcon color="success" />, category: "Administration" },
    { title: "MedIntel AI Monitoring", path: "/admin/ai", icon: <SmartToyIcon color="secondary" />, category: "Administration" },
    { title: "System Health Diagnostics", path: "/admin/system", icon: <MonitorHeartIcon color="error" />, category: "Administration" },
    { title: "Security Audit Logs", path: "/admin/audit", icon: <DvrIcon color="warning" />, category: "Administration" },
  ];

  const allCommands = isAdmin ? [...commands, ...adminCommands] : commands;

  const filteredCommands = allCommands.filter((cmd) =>
    cmd.title.toLowerCase().includes(query.toLowerCase())
  );

  const handleSelect = (path) => {
    navigate(path);
    onClose();
    setQuery("");
  };

  return (
    <Dialog
      open={open}
      onClose={onClose}
      fullWidth
      maxWidth="sm"
      PaperProps={{
        sx: {
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          overflow: "hidden",
          top: -100,
        },
      }}
    >
      <Box sx={{ display: "flex", alignItems: "center", px: 2, py: 1.5, borderBottom: "1px solid", borderColor: "divider" }}>
        <SearchIcon color="primary" sx={{ mr: 1.5, fontSize: 26 }} />
        <InputBase
          placeholder="Search commands, medications, or pages... (Type to filter)"
          fullWidth
          autoFocus
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          sx={{ fontSize: "1.05rem", fontWeight: 500 }}
        />
        <Chip label="ESC to close" size="small" variant="outlined" />
      </Box>

      <DialogContent sx={{ p: 0, maxHeight: 420 }}>
        {filteredCommands.length === 0 ? (
          <Box sx={{ p: 4, textAlign: "center" }}>
            <Typography color="text.secondary">No matching commands found.</Typography>
          </Box>
        ) : (
          <List disablePadding sx={{ py: 1 }}>
            {filteredCommands.map((cmd, index) => (
              <ListItemButton
                key={index}
                onClick={() => handleSelect(cmd.path)}
                sx={{ py: 1.5, px: 3, "&:hover": { bgcolor: "action.hover" } }}
              >
                <ListItemIcon sx={{ minWidth: 42 }}>{cmd.icon}</ListItemIcon>
                <ListItemText
                  primary={<Typography fontWeight="600">{cmd.title}</Typography>}
                  secondary={<Typography variant="caption" color="text.secondary">{cmd.category}</Typography>}
                />
              </ListItemButton>
            ))}
          </List>
        )}
      </DialogContent>
    </Dialog>
  );
}
