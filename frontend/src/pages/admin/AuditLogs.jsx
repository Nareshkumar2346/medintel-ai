import { useState, useEffect } from "react";
import {
  Alert,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from "@mui/material";

import DvrIcon from "@mui/icons-material/Dvr";
import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import RefreshIcon from "@mui/icons-material/Refresh";

import { useNavigate } from "react-router-dom";
import { getAuditLogs } from "../../services/auditService";

function AuditLogs() {
  const navigate = useNavigate();

  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchLogs = async () => {
    try {
      setLoading(true);
      setError("");
      const res = await getAuditLogs();
      setLogs(res.data || []);
    } catch (err) {
      console.error("Failed to load audit logs:", err);
      setError("Unable to load security audit logs.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLogs();
  }, []);

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 4, flexWrap: "wrap", gap: 2 }}>
        <Box sx={{ display: "flex", alignItems: "center" }}>
          <DvrIcon color="warning" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              Security Audit Logs
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Track administrative security actions, user account updates, role shifts, and system audit events.
            </Typography>
          </Box>
        </Box>

        <Box sx={{ display: "flex", gap: 2 }}>
          <Button variant="outlined" color="primary" startIcon={<RefreshIcon />} onClick={fetchLogs} disabled={loading} sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}>
            Refresh Logs
          </Button>
          <Button variant="outlined" color="primary" startIcon={<ArrowBackIcon />} onClick={() => navigate("/admin")} sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}>
            Back to Admin
          </Button>
        </Box>
      </Box>

      {error && <Alert severity="error" sx={{ mb: 3, borderRadius: 3 }}>{error}</Alert>}

      {/* AUDIT LOG TABLE */}
      {loading ? (
        <Box sx={{ display: "flex", justifyContent: "center", py: 8 }}>
          <CircularProgress color="primary" />
        </Box>
      ) : (
        <Card elevation={0} sx={{ borderRadius: 3, border: "1px solid", borderColor: "divider", overflow: "hidden" }}>
          <CardContent sx={{ p: 0 }}>
            <TableContainer>
              <Table>
                <TableHead sx={{ bgcolor: "background.subtle" }}>
                  <TableRow>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">ID</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Action Event</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Performed By</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Details & Scope</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Timestamp</Typography></TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {logs.length === 0 ? (
                    <TableRow>
                      <TableCell colSpan={5} align="center" sx={{ py: 6 }}>
                        <Typography variant="body1" color="text.secondary" fontWeight="600">
                          No security audit logs recorded yet.
                        </Typography>
                      </TableCell>
                    </TableRow>
                  ) : (
                    logs.map((log) => (
                      <TableRow key={log.id} hover sx={{ transition: "background-color 0.15s ease" }}>
                        <TableCell sx={{ fontWeight: 700 }}>{log.id}</TableCell>
                        <TableCell>
                          <Chip label={log.action} size="small" color="warning" variant="outlined" sx={{ fontWeight: 700 }} />
                        </TableCell>
                        <TableCell sx={{ fontWeight: 700 }}>{log.performedBy || "SYSTEM"}</TableCell>
                        <TableCell color="text.secondary">{log.details}</TableCell>
                        <TableCell sx={{ whiteSpace: "nowrap" }}>{new Date(log.timestamp).toLocaleString()}</TableCell>
                      </TableRow>
                    ))
                  )}
                </TableBody>
              </Table>
            </TableContainer>
          </CardContent>
        </Card>
      )}
    </Box>
  );
}

export default AuditLogs;
