import { useState } from "react";
import {
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  Grid,
  Paper,
  TextField,
  Typography,
} from "@mui/material";

import SearchIcon from "@mui/icons-material/Search";
import MedicationIcon from "@mui/icons-material/Medication";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import FolderSpecialIcon from "@mui/icons-material/FolderSpecial";
import HealthAndSafetyIcon from "@mui/icons-material/HealthAndSafety";
import ArrowForwardIcon from "@mui/icons-material/ArrowForward";
import VerifiedUserIcon from "@mui/icons-material/VerifiedUser";

import { useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";

function Dashboard() {
  const navigate = useNavigate();
  const { user } = useSelector((state) => state.auth);

  const userName = user?.email ? user.email.split("@")[0] : "User";
  const [searchQuery, setSearchQuery] = useState("");

  const handleSearchSubmit = (e) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/drugs?query=${encodeURIComponent(searchQuery.trim())}`);
    } else {
      navigate("/drugs");
    }
  };

  const quickActions = [
    { title: "Search Medications", path: "/drugs", icon: <MedicationIcon color="primary" />, color: "#0284c7", desc: "Explore dosage, side effects & details" },
    { title: "Check Interaction", path: "/interactions", icon: <CompareArrowsIcon color="warning" />, color: "#f59e0b", desc: "Evaluate 2-drug cross interaction risk" },
    { title: "Ask MedIntel AI", path: "/ai", icon: <SmartToyIcon color="secondary" />, color: "#8b5cf6", desc: "AI medication safety guidance" },
    { title: "My Cabinet", path: "/cabinet", icon: <FolderSpecialIcon color="info" />, color: "#06b6d4", desc: "Saved personal medication list" },
    { title: "Safety Center", path: "/safety", icon: <HealthAndSafetyIcon color="success" />, color: "#10b981", desc: "Dosage rules & interaction guide" },
  ];

  return (
    <Box sx={{ width: "100%", maxWidth: 1400, mx: "auto" }}>
      {/* COMMAND CENTER HERO HEADER */}
      <Paper
        elevation={0}
        sx={{
          p: { xs: 3, md: 4 },
          borderRadius: 3,
          background: (theme) =>
            theme.palette.mode === "dark"
              ? "linear-gradient(135deg, #0c4a6e 0%, #0b1329 100%)"
              : "linear-gradient(135deg, #0284c7 0%, #0f172a 100%)",
          color: "#ffffff",
          mb: 4,
          position: "relative",
          overflow: "hidden",
          border: "1px solid",
          borderColor: (theme) =>
            theme.palette.mode === "dark"
              ? "rgba(56, 189, 248, 0.25)"
              : "rgba(2, 132, 199, 0.2)",
          boxShadow: (theme) =>
            theme.palette.mode === "dark"
              ? "0 8px 24px rgba(0, 0, 0, 0.4)"
              : "0 8px 24px rgba(2, 132, 199, 0.15)",
        }}
      >
        <Grid container spacing={3} alignItems="center">
          <Grid item xs={12}>
            <Chip
              icon={<VerifiedUserIcon sx={{ fontSize: 16, color: "#ffffff !important" }} />}
              label="MEDINTEL COMMAND CENTER"
              size="small"
              sx={{ bgcolor: "rgba(255,255,255,0.15)", color: "#ffffff", fontWeight: 800, mb: 2, backdropFilter: "blur(4px)" }}
            />
            <Typography variant="h3" fontWeight="800" sx={{ mb: 1, textTransform: "capitalize", letterSpacing: "-0.5px" }}>
              Welcome back, {userName}! 👋
            </Typography>
            <Typography variant="subtitle1" sx={{ opacity: 0.9, mb: 3.5, lineHeight: 1.6, maxWidth: 750 }}>
              Your personalized medication safety overview. Cross-reference active ingredients, search drug entries, or consult MedIntel AI.
            </Typography>

            {/* QUICK SEARCH BAR */}
            <form onSubmit={handleSearchSubmit}>
              <Box
                sx={{
                  display: "flex",
                  alignItems: "center",
                  bgcolor: (theme) =>
                    theme.palette.mode === "dark" ? "#131f37" : "#ffffff",
                  borderRadius: 2.5,
                  p: 0.8,
                  maxWidth: 680,
                  border: "1px solid",
                  borderColor: (theme) =>
                    theme.palette.mode === "dark" ? "rgba(255, 255, 255, 0.15)" : "transparent",
                  boxShadow: "0 8px 20px rgba(0,0,0,0.18)",
                }}
              >
                <SearchIcon color="primary" sx={{ ml: 1.5, mr: 1, fontSize: 26 }} />
                <TextField
                  variant="standard"
                  placeholder="Search brand, generic name, or therapeutic category..."
                  fullWidth
                  InputProps={{ disableUnderline: true }}
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  sx={{
                    input: {
                      color: (theme) =>
                        theme.palette.mode === "dark" ? "#f8fafc" : "#0f172a",
                      fontWeight: 600,
                      fontSize: "0.95rem",
                      "&::placeholder": {
                        color: (theme) =>
                          theme.palette.mode === "dark" ? "#94a3b8" : "#64748b",
                        opacity: 1,
                      },
                    },
                  }}
                />
                <Button
                  type="submit"
                  variant="contained"
                  color="primary"
                  sx={{ px: 3.5, py: 1.1, borderRadius: 2, fontWeight: 700, whiteSpace: "nowrap" }}
                >
                  Search
                </Button>
              </Box>
            </form>
          </Grid>
        </Grid>
      </Paper>

      {/* QUICK ACTIONS CARDS */}
      <Typography variant="h5" fontWeight="700" color="primary" sx={{ mb: 2.5 }}>
        Intelligent Safety Modules
      </Typography>

      <Grid container spacing={3}>
        {quickActions.map((action, idx) => (
          <Grid item xs={12} sm={6} md={4} key={idx}>
            <Card
              elevation={0}
              onClick={() => navigate(action.path)}
              sx={{
                height: "100%",
                borderRadius: 3,
                border: "1px solid",
                borderColor: "divider",
                cursor: "pointer",
                transition: "all 0.2s ease",
                "&:hover": {
                  transform: "translateY(-3px)",
                  boxShadow: (theme) => theme.shadows[4],
                  borderColor: action.color,
                },
              }}
            >
              <CardContent sx={{ p: 3, display: "flex", flexDirection: "column", height: "100%", justifyContent: "space-between" }}>
                <Box>
                  <Box sx={{ display: "flex", alignItems: "center", mb: 2 }}>
                    <Box
                      sx={{
                        p: 1.5,
                        borderRadius: 2.5,
                        bgcolor: (theme) =>
                          theme.palette.mode === "dark"
                            ? "rgba(255,255,255,0.06)"
                            : `${action.color}15`,
                        mr: 2,
                        display: "flex",
                      }}
                    >
                      {action.icon}
                    </Box>
                    <Typography variant="h6" fontWeight="700">
                      {action.title}
                    </Typography>
                  </Box>
                  <Typography variant="body2" color="text.secondary" sx={{ mb: 2, lineHeight: 1.6 }}>
                    {action.desc}
                  </Typography>
                </Box>

                <Box sx={{ display: "flex", alignItems: "center", color: action.color, fontWeight: 700, fontSize: "0.875rem", mt: 1 }}>
                  Open Module <ArrowForwardIcon sx={{ ml: 1, fontSize: 18 }} />
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}

export default Dashboard;