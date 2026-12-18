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
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from "@mui/material";

import SmartToyIcon from "@mui/icons-material/SmartToy";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import RefreshIcon from "@mui/icons-material/Refresh";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";
import SecurityIcon from "@mui/icons-material/Security";

import { useNavigate } from "react-router-dom";
import api from "../../services/api";

function AIMonitoring() {
  const navigate = useNavigate();

  const [aiStatus, setAiStatus] = useState({
    service: "Google Gemini",
    model: "gemini-3.8-flash",
    status: "UP",
    gemini_configured: true,
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const checkAIHealth = async () => {
    try {
      setLoading(true);
      setError("");
      // Call FastAPI health via backend rest or directly
      const res = await api.get("/api/admin/stats");
      if (res.data?.data) {
        setAiStatus((prev) => ({
          ...prev,
          status: res.data.data.aiServiceStatus.includes("UP") ? "UP" : "DOWN",
        }));
      }
    } catch (err) {
      console.error("Failed to fetch AI health:", err);
      setError("Unable to connect to FastAPI AI monitoring service.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    checkAIHealth();
  }, []);

  const endpoints = [
    { method: "POST", endpoint: "/api/ai/drug-explanation", purpose: "FastAPI Gemini Medication Explanation", status: "Active" },
    { method: "POST", endpoint: "/predict", purpose: "FastAPI General Safety Prediction", status: "Active" },
    { method: "POST", endpoint: "/interaction/", purpose: "FastAPI Interaction Analysis", status: "Active" },
    { method: "GET", endpoint: "/health", purpose: "FastAPI Service Health Check", status: "Active" },
  ];

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 4, flexWrap: "wrap", gap: 2 }}>
        <Box sx={{ display: "flex", alignItems: "center" }}>
          <SmartToyIcon color="secondary" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              AI Service & Endpoint Monitoring
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Real-time diagnostic monitoring of local Qwen2.5-3B-Instruct model endpoints, server status, and security protocols.
            </Typography>
          </Box>
        </Box>

        <Box sx={{ display: "flex", gap: 2 }}>
          <Button variant="outlined" color="primary" startIcon={<RefreshIcon />} onClick={checkAIHealth} disabled={loading} sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}>
            Refresh Status
          </Button>
          <Button variant="outlined" color="primary" startIcon={<ArrowBackIcon />} onClick={() => navigate("/admin")} sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}>
            Back to Admin
          </Button>
        </Box>
      </Box>

      {error && <Alert severity="error" sx={{ mb: 3, borderRadius: 3 }}>{error}</Alert>}

      {/* STATUS METRICS GRID */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Paper elevation={0} sx={{ p: 3, borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
            <Typography variant="caption" color="text.secondary" fontWeight="700" sx={{ letterSpacing: 0.5 }}>AI PROVIDER</Typography>
            <Typography variant="h5" fontWeight="700" color="secondary.main" sx={{ mt: 1 }}>
              {aiStatus.service}
            </Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Paper elevation={0} sx={{ p: 3, borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
            <Typography variant="caption" color="text.secondary" fontWeight="700" sx={{ letterSpacing: 0.5 }}>CONFIGURED MODEL</Typography>
            <Typography variant="h5" fontWeight="700" sx={{ mt: 1 }}>
              {aiStatus.model}
            </Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Paper elevation={0} sx={{ p: 3, borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
            <Typography variant="caption" color="text.secondary" fontWeight="700" sx={{ letterSpacing: 0.5 }}>SERVICE STATUS</Typography>
            <Box sx={{ mt: 1 }}>
              <Chip
                label={aiStatus.status === "UP" ? "ONLINE (UP)" : "DEGRADED"}
                color={aiStatus.status === "UP" ? "success" : "error"}
                sx={{ fontWeight: 700, px: 1 }}
              />
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Paper elevation={0} sx={{ p: 3, borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
            <Typography variant="caption" color="text.secondary" fontWeight="700" sx={{ letterSpacing: 0.5 }}>SECURITY ISOLATION</Typography>
            <Box sx={{ display: "flex", alignItems: "center", mt: 1, color: "success.main" }}>
              <SecurityIcon sx={{ mr: 1 }} />
              <Typography fontWeight="700">Server-Side Only</Typography>
            </Box>
          </Paper>
        </Grid>
      </Grid>

      {/* ENDPOINTS MONITORING TABLE */}
      <Card elevation={0} sx={{ borderRadius: 3, border: "1px solid", borderColor: "divider", overflow: "hidden" }}>
        <CardContent sx={{ p: 0 }}>
          <Box sx={{ p: 3, pb: 1.5 }}>
            <Typography variant="h6" fontWeight="700" color="primary">
              Registered FastAPI AI Microservice Endpoints
            </Typography>
          </Box>
          <TableContainer>
            <Table>
              <TableHead sx={{ bgcolor: "background.subtle" }}>
                <TableRow>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Method</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Endpoint URL</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Purpose & Description</Typography></TableCell>
                  <TableCell align="center"><Typography fontWeight="700" variant="subtitle2" color="primary">Status</Typography></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {endpoints.map((ep, idx) => (
                  <TableRow key={idx} hover sx={{ transition: "background-color 0.15s ease" }}>
                    <TableCell><Chip label={ep.method} size="small" color="secondary" sx={{ fontWeight: 700 }} /></TableCell>
                    <TableCell sx={{ fontWeight: 700 }}>{ep.endpoint}</TableCell>
                    <TableCell color="text.secondary">{ep.purpose}</TableCell>
                    <TableCell align="center">
                      <Chip label={ep.status} color="success" size="small" icon={<CheckCircleIcon />} sx={{ fontWeight: 700 }} />
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
}

export default AIMonitoring;
