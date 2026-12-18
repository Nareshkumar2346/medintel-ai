import { useState, useEffect } from "react";
import {
  Alert,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Dialog,
  DialogActions,
  DialogContent,
  DialogTitle,
  Divider,
  Grid,
  IconButton,
  Paper,
  TextField,
  Tooltip,
  Typography,
} from "@mui/material";

import FolderSpecialIcon from "@mui/icons-material/FolderSpecial";
import AddIcon from "@mui/icons-material/Add";
import DeleteIcon from "@mui/icons-material/Delete";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import AccessTimeIcon from "@mui/icons-material/AccessTime";

import { useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";
import { getUserCabinet, addToUserCabinet, removeFromUserCabinet } from "../../services/cabinetService";

function MyCabinet() {
  const navigate = useNavigate();
  const { user } = useSelector((state) => state.auth);
  const userEmail = user?.email || localStorage.getItem("email") || "";

  const [cabinetItems, setCabinetItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Add Dialog State
  const [addOpen, setAddOpen] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [newMed, setNewMed] = useState({
    drugName: "",
    genericName: "",
    category: "General",
    dosage: "",
    notes: "",
    reminderFrequency: "Once Daily",
  });

  useEffect(() => {
    if (userEmail) loadCabinet();
  }, [userEmail]);

  const loadCabinet = async () => {
    try {
      setLoading(true);
      setError("");
      const res = await getUserCabinet(userEmail);
      setCabinetItems(res.data || []);
    } catch (err) {
      console.error("Failed to load user cabinet:", err);
      setError("Unable to load your saved medications cabinet.");
    } finally {
      setLoading(false);
    }
  };

  const handleAddSubmit = async (e) => {
    e.preventDefault();
    if (!newMed.drugName.trim()) return;

    try {
      setSubmitting(true);
      await addToUserCabinet({
        userEmail: userEmail,
        drugName: newMed.drugName.trim(),
        genericName: newMed.genericName.trim(),
        category: newMed.category,
        dosage: newMed.dosage.trim(),
        notes: newMed.notes.trim(),
        reminderFrequency: newMed.reminderFrequency,
      });

      setAddOpen(false);
      setNewMed({
        drugName: "",
        genericName: "",
        category: "General",
        dosage: "",
        notes: "",
        reminderFrequency: "Once Daily",
      });
      loadCabinet();
    } catch (err) {
      alert(err.response?.data?.message || "Failed to save medication to cabinet.");
    } finally {
      setSubmitting(false);
    }
  };

  const handleRemove = async (id) => {
    if (!window.confirm("Remove this medication from your personal cabinet?")) return;
    try {
      await removeFromUserCabinet(id);
      loadCabinet();
    } catch (err) {
      alert("Failed to remove medication.");
    }
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 4, flexWrap: "wrap", gap: 2 }}>
        <Box sx={{ display: "flex", alignItems: "center" }}>
          <FolderSpecialIcon color="info" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              My Personal Medications Cabinet
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Manage your saved personal medications, dosage schedules, and personalized notes.
            </Typography>
          </Box>
        </Box>

        <Button
          variant="contained"
          color="info"
          startIcon={<AddIcon />}
          onClick={() => setAddOpen(true)}
          sx={{ borderRadius: 2, px: 3, py: 1.1, fontWeight: 700 }}
        >
          Add Medication to Cabinet
        </Button>
      </Box>

      {error && <Alert severity="error" sx={{ mb: 3, borderRadius: 3 }}>{error}</Alert>}

      {/* CABINET GRID */}
      {loading ? (
        <Box sx={{ display: "flex", justifyContent: "center", py: 8 }}>
          <CircularProgress color="info" />
        </Box>
      ) : cabinetItems.length === 0 ? (
        <Paper elevation={0} sx={{ p: 6, textAlign: "center", borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
          <FolderSpecialIcon color="action" sx={{ fontSize: 64, mb: 2, opacity: 0.6 }} />
          <Typography variant="h6" fontWeight="700" color="text.secondary" gutterBottom>
            Your Personal Cabinet is Empty
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3.5, maxWidth: 480, mx: "auto" }}>
            Save medications from Search or click below to manually add your prescribed medicines and reminders.
          </Typography>
          <Button variant="contained" color="info" startIcon={<AddIcon />} onClick={() => setAddOpen(true)} sx={{ borderRadius: 2, px: 3, fontWeight: 700 }}>
            Add First Medication
          </Button>
        </Paper>
      ) : (
        <Grid container spacing={3}>
          {cabinetItems.map((item) => (
            <Grid item xs={12} sm={6} md={4} key={item.id}>
              <Card
                elevation={0}
                sx={{
                  height: "100%",
                  borderRadius: 3,
                  border: "1px solid",
                  borderColor: "divider",
                  display: "flex",
                  flexDirection: "column",
                  justifyContent: "space-between",
                  transition: "all 0.2s ease",
                  "&:hover": {
                    transform: "translateY(-3px)",
                    boxShadow: (theme) => theme.shadows[4],
                  },
                }}
              >
                <CardContent sx={{ p: 3 }}>
                  <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 1 }}>
                    <Typography variant="h6" fontWeight="700">
                      {item.drugName}
                    </Typography>
                    <Chip label={item.category || "General"} size="small" color="info" variant="outlined" sx={{ fontWeight: 700 }} />
                  </Box>

                  {item.genericName && (
                    <Typography variant="subtitle2" color="secondary.main" fontWeight="600" gutterBottom>
                      Generic: {item.genericName}
                    </Typography>
                  )}

                  <Divider sx={{ my: 1.5 }} />

                  {item.dosage && (
                    <Typography variant="body2" color="text.secondary" sx={{ mb: 0.5 }}>
                      <strong>Standard Dosage:</strong> {item.dosage}
                    </Typography>
                  )}

                  {item.reminderFrequency && (
                    <Box sx={{ display: "flex", alignItems: "center", color: "info.main", my: 1 }}>
                      <AccessTimeIcon sx={{ fontSize: 18, mr: 0.8 }} />
                      <Typography variant="caption" fontWeight="700">
                        Schedule: {item.reminderFrequency}
                      </Typography>
                    </Box>
                  )}

                  {item.notes && (
                    <Paper variant="outlined" sx={{ p: 1.5, mt: 1.5, borderRadius: 2, bgcolor: "background.subtle" }}>
                      <Typography variant="caption" color="text.secondary" display="block" fontWeight="700">
                        Personal Notes:
                      </Typography>
                      <Typography variant="body2">{item.notes}</Typography>
                    </Paper>
                  )}
                </CardContent>

                {/* CARD ACTIONS */}
                <Box sx={{ p: 2, pt: 0, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                  <Box sx={{ display: "flex", gap: 1 }}>
                    <Tooltip title="Ask MedIntel AI about this drug">
                      <IconButton color="secondary" onClick={() => navigate(`/ai?drug=${encodeURIComponent(item.drugName)}`)}>
                        <SmartToyIcon />
                      </IconButton>
                    </Tooltip>
                    <Tooltip title="Check Interactions">
                      <IconButton color="warning" onClick={() => navigate(`/interactions?drug1=${encodeURIComponent(item.drugName)}`)}>
                        <CompareArrowsIcon />
                      </IconButton>
                    </Tooltip>
                  </Box>

                  <IconButton color="error" onClick={() => handleRemove(item.id)}>
                    <DeleteIcon />
                  </IconButton>
                </Box>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}

      {/* ADD MEDICATION MODAL */}
      <Dialog open={addOpen} onClose={() => setAddOpen(false)} maxWidth="sm" fullWidth PaperProps={{ sx: { borderRadius: 3, border: "1px solid", borderColor: "divider" } }}>
        <form onSubmit={handleAddSubmit}>
          <DialogTitle fontWeight="800" sx={{ p: 3, pb: 1 }}>Add Medication to Personal Cabinet</DialogTitle>
          <DialogContent dividers sx={{ p: 3 }}>
            <Grid container spacing={2.5}>
              <Grid item xs={12}>
                <TextField
                  fullWidth
                  required
                  label="Medication Name *"
                  placeholder="e.g. Paracetamol, Lisinopril, Metformin"
                  value={newMed.drugName}
                  onChange={(e) => setNewMed({ ...newMed, drugName: e.target.value })}
                />
              </Grid>
              <Grid item xs={12} sm={6}>
                <TextField
                  fullWidth
                  label="Generic Name"
                  placeholder="e.g. Acetaminophen"
                  value={newMed.genericName}
                  onChange={(e) => setNewMed({ ...newMed, genericName: e.target.value })}
                />
              </Grid>
              <Grid item xs={12} sm={6}>
                <TextField
                  fullWidth
                  label="Dosage"
                  placeholder="e.g. 500mg"
                  value={newMed.dosage}
                  onChange={(e) => setNewMed({ ...newMed, dosage: e.target.value })}
                />
              </Grid>
              <Grid item xs={12}>
                <TextField
                  fullWidth
                  label="Schedule / Frequency"
                  placeholder="e.g. Twice daily with meals"
                  value={newMed.reminderFrequency}
                  onChange={(e) => setNewMed({ ...newMed, reminderFrequency: e.target.value })}
                />
              </Grid>
              <Grid item xs={12}>
                <TextField
                  fullWidth
                  multiline
                  rows={2}
                  label="Personal Notes"
                  placeholder="e.g. Prescribed by Dr. Smith for mild fever"
                  value={newMed.notes}
                  onChange={(e) => setNewMed({ ...newMed, notes: e.target.value })}
                />
              </Grid>
            </Grid>
          </DialogContent>

          <DialogActions sx={{ p: 2.5, bgcolor: "background.subtle" }}>
            <Button onClick={() => setAddOpen(false)} disabled={submitting}>Cancel</Button>
            <Button type="submit" variant="contained" color="info" disabled={submitting} sx={{ borderRadius: 2.5, px: 3, fontWeight: 700 }}>
              {submitting ? "Saving..." : "Save to Cabinet"}
            </Button>
          </DialogActions>
        </form>
      </Dialog>
    </Box>
  );
}

export default MyCabinet;
