import {
  Box,
  Button,
  Card,
  CardContent,
  CircularProgress,
  Grid,
  Typography,
  Chip,
  Paper,
  Divider,
} from "@mui/material";

import PeopleIcon from "@mui/icons-material/People";
import MedicationIcon from "@mui/icons-material/Medication";
import StorageIcon from "@mui/icons-material/Storage";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import MonitorHeartIcon from "@mui/icons-material/MonitorHeart";
import RefreshIcon from "@mui/icons-material/Refresh";

import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import { getAdminStats } from "../../services/adminDrugService";

function AdminDashboard() {
  const navigate = useNavigate();

  const [stats, setStats] = useState({
    totalUsers: 0,
    totalDrugs: 0,
    totalInteractions: 0,
    backendStatus: "UP",
    databaseStatus: "UP (PostgreSQL)",
    aiServiceStatus: "Checking...",
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadDashboardStats = async () => {
    try {
      setLoading(true);
      setError("");
      const response = await getAdminStats();
      if (response && response.data) {
        setStats(response.data);
      }
    } catch (err) {
      console.error("Failed to load admin dashboard stats:", err);
      setError(
        err.response?.data?.message ||
          "Unable to load real-time system metrics."
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDashboardStats();
  }, []);

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box
        sx={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          mb: 4,
          flexWrap: "wrap",
          gap: 2,
        }}
      >
        <Box>
          <Typography variant="h4" fontWeight="800" color="primary" gutterBottom>
            Admin Command Center
          </Typography>
          <Typography variant="body1" color="text.secondary">
            Manage system users, medication records, system diagnostic health, and AI service endpoints.
          </Typography>
        </Box>
        <Button
          variant="outlined"
          color="primary"
          startIcon={<RefreshIcon />}
          onClick={loadDashboardStats}
          disabled={loading}
          sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}
        >
          Refresh Metrics
        </Button>
      </Box>

      {/* LOADING */}
      {loading ? (
        <Box sx={{ display: "flex", justifyContent: "center", py: 8 }}>
          <CircularProgress color="primary" />
        </Box>
      ) : (
        <>
          {error && (
            <Alert severity="error" sx={{ mb: 3, borderRadius: 3 }}>
              {error}
            </Alert>
          )}

          {/* STATISTICS GRID */}
          <Grid container spacing={3} sx={{ mb: 4 }}>
            {/* TOTAL USERS */}
            <Grid item xs={12} sm={6} md={3}>
              <Paper
                elevation={0}
                sx={{
                  p: 3,
                  borderRadius: 3,
                  border: "1px solid",
                  borderColor: "divider",
                  transition: "all 0.2s ease",
                  "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
                }}
              >
                <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 2 }}>
                  <Box sx={{ p: 1.5, bgcolor: "primary.subtle", borderRadius: 3, color: "primary.main", display: "flex" }}>
                    <PeopleIcon fontSize="large" />
                  </Box>
                  <Chip label="User Registry" color="primary" size="small" variant="outlined" sx={{ fontWeight: 800 }} />
                </Box>
                <Typography variant="caption" color="text.secondary" fontWeight="800" sx={{ letterSpacing: 0.5 }}>
                  TOTAL REGISTERED USERS
                </Typography>
                <Typography variant="h3" fontWeight="800" sx={{ mt: 0.5 }}>
                  {stats.totalUsers}
                </Typography>
              </Paper>
            </Grid>

            {/* TOTAL DRUGS */}
            <Grid item xs={12} sm={6} md={3}>
              <Paper
                elevation={0}
                sx={{
                  p: 3,
                  borderRadius: 3,
                  border: "1px solid",
                  borderColor: "divider",
                  transition: "all 0.2s ease",
                  "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
                }}
              >
                <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 2 }}>
                  <Box sx={{ p: 1.5, bgcolor: "success.subtle", borderRadius: 3, color: "success.main", display: "flex" }}>
                    <MedicationIcon fontSize="large" />
                  </Box>
                  <Chip label="Master Catalog" color="success" size="small" variant="outlined" sx={{ fontWeight: 800 }} />
                </Box>
                <Typography variant="caption" color="text.secondary" fontWeight="800" sx={{ letterSpacing: 0.5 }}>
                  TOTAL DRUG RECORDS
                </Typography>
                <Typography variant="h3" fontWeight="800" sx={{ mt: 0.5 }}>
                  {stats.totalDrugs}
                </Typography>
              </Paper>
            </Grid>

            {/* TOTAL INTERACTIONS */}
            <Grid item xs={12} sm={6} md={3}>
              <Paper
                elevation={0}
                sx={{
                  p: 3,
                  borderRadius: 3,
                  border: "1px solid",
                  borderColor: "divider",
                  transition: "all 0.2s ease",
                  "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
                }}
              >
                <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 2 }}>
                  <Box sx={{ p: 1.5, bgcolor: "warning.subtle", borderRadius: 3, color: "warning.dark", display: "flex" }}>
                    <MonitorHeartIcon fontSize="large" />
                  </Box>
                  <Chip label="DDI Callset" color="warning" size="small" variant="outlined" sx={{ fontWeight: 800 }} />
                </Box>
                <Typography variant="caption" color="text.secondary" fontWeight="800" sx={{ letterSpacing: 0.5 }}>
                  VERIFIED DDI FACTS
                </Typography>
                <Typography variant="h3" fontWeight="800" sx={{ mt: 0.5 }}>
                  {stats.totalInteractions}
                </Typography>
              </Paper>
            </Grid>

            {/* AI SERVICE STATUS */}
            <Grid item xs={12} sm={6} md={3}>
              <Paper
                elevation={0}
                sx={{
                  p: 3,
                  borderRadius: 3,
                  border: "1px solid",
                  borderColor: "divider",
                  transition: "all 0.2s ease",
                  "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
                }}
              >
                <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 2 }}>
                  <Box sx={{ p: 1.5, bgcolor: "secondary.subtle", borderRadius: 3, color: "secondary.main", display: "flex" }}>
                    <SmartToyIcon fontSize="large" />
                  </Box>
                  <Chip label="Local Qwen Engine" color="secondary" size="small" sx={{ fontWeight: 800 }} />
                </Box>
                <Typography variant="caption" color="text.secondary" fontWeight="800" sx={{ letterSpacing: 0.5 }}>
                  AI SERVICE STATUS
                </Typography>
                <Box sx={{ mt: 1 }}>
                  <Chip
                    label={stats.aiServiceStatus || "UP"}
                    color={stats.aiServiceStatus?.includes("UP") ? "success" : "warning"}
                    sx={{ fontWeight: 800, px: 1 }}
                  />
                </Box>
              </Paper>
            </Grid>
          </Grid>

          {/* SYSTEM HEALTH OVERVIEW */}
          <Paper elevation={0} sx={{ p: { xs: 3, sm: 4 }, borderRadius: 3, border: "1px solid", borderColor: "divider", mb: 4 }}>
            <Typography variant="h6" fontWeight="700" color="primary" gutterBottom>
              System Microservices & Database Health
            </Typography>
            <Divider sx={{ my: 2 }} />

            <Grid container spacing={3}>
              <Grid item xs={12} md={4}>
                <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", p: 2, bgcolor: "background.subtle", borderRadius: 2.5, border: "1px solid", borderColor: "divider" }}>
                  <Box sx={{ display: "flex", alignItems: "center" }}>
                    <StorageIcon color="primary" sx={{ mr: 1.5 }} />
                    <Typography variant="body1" fontWeight="700">PostgreSQL 17 Database</Typography>
                  </Box>
                  <Chip label={stats.databaseStatus} color="success" size="small" sx={{ fontWeight: 700 }} />
                </Box>
              </Grid>

              <Grid item xs={12} md={4}>
                <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", p: 2, bgcolor: "background.subtle", borderRadius: 2.5, border: "1px solid", borderColor: "divider" }}>
                  <Box sx={{ display: "flex", alignItems: "center" }}>
                    <MonitorHeartIcon color="success" sx={{ mr: 1.5 }} />
                    <Typography variant="body1" fontWeight="700">Spring Boot Backend (:8081)</Typography>
                  </Box>
                  <Chip label={stats.backendStatus} color="success" size="small" sx={{ fontWeight: 700 }} />
                </Box>
              </Grid>

              <Grid item xs={12} md={4}>
                <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", p: 2, bgcolor: "background.subtle", borderRadius: 2.5, border: "1px solid", borderColor: "divider" }}>
                  <Box sx={{ display: "flex", alignItems: "center" }}>
                    <SmartToyIcon color="secondary" sx={{ mr: 1.5 }} />
                    <Typography variant="body1" fontWeight="700">FastAPI Qwen AI (:8000)</Typography>
                  </Box>
                  <Chip
                    label={stats.aiServiceStatus}
                    color={stats.aiServiceStatus?.includes("UP") ? "success" : "warning"}
                    size="small"
                    sx={{ fontWeight: 700 }}
                  />
                </Box>
              </Grid>
            </Grid>
          </Paper>

          {/* ADMIN ACTIONS */}
          <Box sx={{ mt: 4 }}>
            <Typography variant="h5" fontWeight="700" color="primary" sx={{ mb: 3 }}>
              Management & Operations Modules
            </Typography>

            <Grid container spacing={3}>
              <Grid item xs={12} sm={6}>
                <Card
                  elevation={0}
                  sx={{
                    borderRadius: 3,
                    border: "1px solid",
                    borderColor: "divider",
                    height: "100%",
                    transition: "all 0.2s ease",
                    "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
                  }}
                >
                  <CardContent sx={{ p: { xs: 3, sm: 4 } }}>
                    <Box sx={{ display: "flex", alignItems: "center", mb: 2 }}>
                      <Box sx={{ p: 1.5, borderRadius: 2.5, bgcolor: "primary.subtle", color: "primary.main", mr: 2, display: "flex" }}>
                        <PeopleIcon fontSize="large" />
                      </Box>
                      <Typography variant="h5" fontWeight="700">
                        User Management
                      </Typography>
                    </Box>
                    <Typography variant="body2" color="text.secondary" paragraph sx={{ lineHeight: 1.6 }}>
                      Inspect user accounts, manage assigned roles (`USER` / `ADMIN`), verify account security details, and delete inactive profiles.
                    </Typography>
                    <Button
                      variant="contained"
                      color="primary"
                      size="large"
                      startIcon={<PeopleIcon />}
                      onClick={() => navigate("/admin/users")}
                      sx={{ mt: 1, borderRadius: 2, fontWeight: 700, px: 3 }}
                    >
                      Manage Users
                    </Button>
                  </CardContent>
                </Card>
              </Grid>

              <Grid item xs={12} sm={6}>
                <Card
                  elevation={0}
                  sx={{
                    borderRadius: 3,
                    border: "1px solid",
                    borderColor: "divider",
                    height: "100%",
                    transition: "all 0.2s ease",
                    "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
                  }}
                >
                  <CardContent sx={{ p: { xs: 3, sm: 4 } }}>
                    <Box sx={{ display: "flex", alignItems: "center", mb: 2 }}>
                      <Box sx={{ p: 1.5, borderRadius: 2.5, bgcolor: "success.subtle", color: "success.main", mr: 2, display: "flex" }}>
                        <MedicationIcon fontSize="large" />
                      </Box>
                      <Typography variant="h5" fontWeight="700">
                        Drug Database Management
                      </Typography>
                    </Box>
                    <Typography variant="body2" color="text.secondary" paragraph sx={{ lineHeight: 1.6 }}>
                      Add new medications, edit standard dosages, side effects, precautions, and remove obsolete drug entries from the master database.
                    </Typography>
                    <Button
                      variant="contained"
                      color="success"
                      size="large"
                      startIcon={<MedicationIcon />}
                      onClick={() => navigate("/admin/drugs")}
                      sx={{ mt: 1, borderRadius: 2, fontWeight: 700, px: 3 }}
                    >
                      Manage Drugs
                    </Button>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          </Box>
        </>
      )}
    </Box>
  );
}

export default AdminDashboard;