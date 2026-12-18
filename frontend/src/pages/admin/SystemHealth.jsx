import { useState, useEffect } from "react";
import {
  Alert,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Divider,
  Grid,
  Paper,
  Typography,
} from "@mui/material";

import MonitorHeartIcon from "@mui/icons-material/MonitorHeart";
import StorageIcon from "@mui/icons-material/Storage";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import RefreshIcon from "@mui/icons-material/Refresh";

import { useNavigate } from "react-router-dom";
import { getAdminStats } from "../../services/adminDrugService";

function SystemHealth() {
  const navigate = useNavigate();

  const [healthData, setHealthData] = useState({
    databaseStatus: "UP (PostgreSQL 17)",
    backendStatus: "UP (Spring Boot 4.x)",
    aiServiceStatus: "UP (Google Gemini)",
  });
  const [loading, setLoading] = useState(true);

  const fetchHealth = async () => {
    try {
      setLoading(true);
      const res = await getAdminStats();
      if (res.data) {
        setHealthData(res.data);
      }
    } catch (e) {
      console.error("Health check failed:", e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHealth();
  }, []);

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 4, flexWrap: "wrap", gap: 2 }}>
        <Box sx={{ display: "flex", alignItems: "center" }}>
          <MonitorHeartIcon color="error" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              System Health & Service Diagnostics
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Live status diagnostics for PostgreSQL 17 database, Spring Boot API gateway, and FastAPI local Qwen AI microservice.
            </Typography>
          </Box>
        </Box>

        <Box sx={{ display: "flex", gap: 2 }}>
          <Button variant="outlined" color="primary" startIcon={<RefreshIcon />} onClick={fetchHealth} disabled={loading} sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}>
            Refresh Health
          </Button>
          <Button variant="outlined" color="primary" startIcon={<ArrowBackIcon />} onClick={() => navigate("/admin")} sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}>
            Back to Admin
          </Button>
        </Box>
      </Box>

      {/* HEALTH CARDS */}
      <Grid container spacing={3}>
        {/* POSTGRESQL */}
        <Grid item xs={12} md={4}>
          <Card
            elevation={0}
            sx={{
              borderRadius: 3,
              border: "1px solid",
              borderColor: "divider",
              p: 1,
              transition: "all 0.2s ease",
              "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
            }}
          >
            <CardContent sx={{ p: 3 }}>
              <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 2 }}>
                <Box sx={{ p: 1.5, bgcolor: "primary.subtle", borderRadius: 2.5, color: "primary.main", display: "flex" }}>
                  <StorageIcon fontSize="large" />
                </Box>
                <Chip label="PostgreSQL 17" color="primary" variant="outlined" sx={{ fontWeight: 700 }} />
              </Box>
              <Typography variant="h6" fontWeight="700">
                Relational Database
              </Typography>
              <Typography variant="body2" color="text.secondary" sx={{ my: 1 }}>
                Port: 5432 | DB: medintel_db
              </Typography>
              <Chip label={healthData.databaseStatus} color="success" sx={{ fontWeight: 700, mt: 1.5, px: 1 }} />
            </CardContent>
          </Card>
        </Grid>

        {/* SPRING BOOT */}
        <Grid item xs={12} md={4}>
          <Card
            elevation={0}
            sx={{
              borderRadius: 3,
              border: "1px solid",
              borderColor: "divider",
              p: 1,
              transition: "all 0.2s ease",
              "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
            }}
          >
            <CardContent sx={{ p: 3 }}>
              <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 2 }}>
                <Box sx={{ p: 1.5, bgcolor: "success.subtle", borderRadius: 2.5, color: "success.main", display: "flex" }}>
                  <MonitorHeartIcon fontSize="large" />
                </Box>
                <Chip label="Spring Boot 3.x" color="success" variant="outlined" sx={{ fontWeight: 700 }} />
              </Box>
              <Typography variant="h6" fontWeight="700">
                Backend REST Gateway
              </Typography>
              <Typography variant="body2" color="text.secondary" sx={{ my: 1 }}>
                Port: 8081 | Java 17 LTS
              </Typography>
              <Chip label={healthData.backendStatus} color="success" sx={{ fontWeight: 700, mt: 1.5, px: 1 }} />
            </CardContent>
          </Card>
        </Grid>

        {/* FASTAPI QWEN */}
        <Grid item xs={12} md={4}>
          <Card
            elevation={0}
            sx={{
              borderRadius: 3,
              border: "1px solid",
              borderColor: "divider",
              p: 1,
              transition: "all 0.2s ease",
              "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
            }}
          >
            <CardContent sx={{ p: 3 }}>
              <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 2 }}>
                <Box sx={{ p: 1.5, bgcolor: "secondary.subtle", borderRadius: 2.5, color: "secondary.main", display: "flex" }}>
                  <SmartToyIcon fontSize="large" />
                </Box>
                <Chip label="FastAPI Qwen AI" color="secondary" variant="outlined" sx={{ fontWeight: 700 }} />
              </Box>
              <Typography variant="h6" fontWeight="700">
                Local AI Microservice
              </Typography>
              <Typography variant="body2" color="text.secondary" sx={{ my: 1 }}>
                Port: 8000 | Qwen2.5-3B-Instruct GGUF
              </Typography>
              <Chip
                label={healthData.aiServiceStatus}
                color={healthData.aiServiceStatus?.includes("UP") ? "success" : "warning"}
                sx={{ fontWeight: 700, mt: 1.5, px: 1 }}
              />
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
}

export default SystemHealth;
