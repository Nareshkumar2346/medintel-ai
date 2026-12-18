import {
  Box,
  Button,
  Card,
  CardContent,
  CircularProgress,
  Dialog,
  DialogActions,
  DialogContent,
  DialogContentText,
  DialogTitle,
  Grid,
  IconButton,
  InputAdornment,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TextField,
  Typography,
} from "@mui/material";

import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import AddIcon from "@mui/icons-material/Add";
import EditIcon from "@mui/icons-material/Edit";
import DeleteIcon from "@mui/icons-material/Delete";
import SearchIcon from "@mui/icons-material/Search";

import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import {
  getAdminDrugs,
  addAdminDrug,
  updateAdminDrug,
  deleteAdminDrug,
} from "../../services/adminDrugService";

function DrugManagement() {
  const navigate = useNavigate();

  const [drugs, setDrugs] = useState([]);
  const [filteredDrugs, setFilteredDrugs] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Dialog states
  const [formOpen, setFormOpen] = useState(false);
  const [isEditing, setIsEditing] = useState(false);
  const [selectedDrugId, setSelectedDrugId] = useState(null);
  const [deleteDialogOpen, setDeleteDialogOpen] = useState(false);
  const [deleting, setDeleting] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  // Form Fields
  const [formData, setFormData] = useState({
    drugName: "",
    genericName: "",
    manufacturer: "",
    category: "",
    dosage: "",
    description: "",
    sideEffects: "",
    precautions: "",
  });

  const loadDrugs = async () => {
    try {
      setLoading(true);
      setError("");
      const response = await getAdminDrugs();
      const list = response.data || [];
      setDrugs(list);
      setFilteredDrugs(list);
    } catch (err) {
      console.error("Failed to load admin drugs:", err);
      setError(err.response?.data?.message || "Unable to load drugs.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDrugs();
  }, []);

  useEffect(() => {
    if (!searchTerm) {
      setFilteredDrugs(drugs);
    } else {
      const lower = searchTerm.toLowerCase();
      setFilteredDrugs(
        drugs.filter(
          (d) =>
            d.drugName?.toLowerCase().includes(lower) ||
            d.genericName?.toLowerCase().includes(lower) ||
            d.category?.toLowerCase().includes(lower) ||
            d.manufacturer?.toLowerCase().includes(lower)
        )
      );
    }
  }, [searchTerm, drugs]);

  const handleOpenAdd = () => {
    setIsEditing(false);
    setSelectedDrugId(null);
    setFormData({
      drugName: "",
      genericName: "",
      manufacturer: "",
      category: "",
      dosage: "",
      description: "",
      sideEffects: "",
      precautions: "",
    });
    setFormOpen(true);
  };

  const handleOpenEdit = (drug) => {
    setIsEditing(true);
    setSelectedDrugId(drug.id);
    setFormData({
      drugName: drug.drugName || "",
      genericName: drug.genericName || "",
      manufacturer: drug.manufacturer || "",
      category: drug.category || "",
      dosage: drug.dosage || "",
      description: drug.description || "",
      sideEffects: drug.sideEffects || "",
      precautions: drug.precautions || "",
    });
    setFormOpen(true);
  };

  const handleOpenDelete = (drug) => {
    setSelectedDrugId(drug.id);
    setFormData((prev) => ({ ...prev, drugName: drug.drugName }));
    setDeleteDialogOpen(true);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      setSubmitting(true);
      if (isEditing) {
        await updateAdminDrug(selectedDrugId, formData);
      } else {
        await addAdminDrug(formData);
      }
      setFormOpen(false);
      loadDrugs();
    } catch (err) {
      console.error("Failed to save drug:", err);
      alert(err.response?.data?.message || "Failed to save drug details.");
    } finally {
      setSubmitting(false);
    }
  };

  const handleDeleteDrug = async () => {
    if (!selectedDrugId) return;
    try {
      setDeleting(true);
      await deleteAdminDrug(selectedDrugId);
      setDeleteDialogOpen(false);
      loadDrugs();
    } catch (err) {
      console.error("Failed to delete drug:", err);
      alert(err.response?.data?.message || "Failed to delete drug.");
    } finally {
      setDeleting(false);
    }
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box
        sx={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          mb: 2,
          flexWrap: "wrap",
          gap: 2,
        }}
      >
        <Typography variant="h4" fontWeight="800" color="primary">
          Drug Database Management
        </Typography>

        <Box sx={{ display: "flex", gap: 2 }}>
          <Button
            variant="contained"
            color="success"
            startIcon={<AddIcon />}
            onClick={handleOpenAdd}
            sx={{ borderRadius: 2.5, px: 3, fontWeight: 700 }}
          >
            Add New Medication
          </Button>

          <Button
            variant="outlined"
            color="primary"
            startIcon={<ArrowBackIcon />}
            onClick={() => navigate("/admin")}
            sx={{ borderRadius: 2.5, px: 3, fontWeight: 700 }}
          >
            Back to Admin
          </Button>
        </Box>
      </Box>

      <Typography variant="body1" color="text.secondary" sx={{ mb: 4 }}>
        Add, update, or remove verified pharmaceutical entries in the MedIntel master database.
      </Typography>

      {/* SEARCH BAR */}
      <Box sx={{ mb: 3 }}>
        <TextField
          placeholder="Search by drug name, generic name, category, manufacturer..."
          variant="outlined"
          fullWidth
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon color="primary" />
              </InputAdornment>
            ),
          }}
        />
      </Box>

      {/* LOADING */}
      {loading && (
        <Box sx={{ display: "flex", justifyContent: "center", my: 6 }}>
          <CircularProgress color="primary" />
        </Box>
      )}

      {/* ERROR */}
      {!loading && error && (
        <Alert severity="error" sx={{ mb: 3, borderRadius: 3 }}>
          {error}
        </Alert>
      )}

      {/* TABLE */}
      {!loading && !error && (
        <Card elevation={0} sx={{ borderRadius: 3, border: "1px solid", borderColor: "divider", overflow: "hidden" }}>
          <CardContent sx={{ p: 0 }}>
            <TableContainer>
              <Table>
                <TableHead sx={{ bgcolor: "background.subtle" }}>
                  <TableRow>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">ID</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Drug Name</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Generic Name</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Category</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Dosage</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Manufacturer</Typography></TableCell>
                    <TableCell align="center"><Typography fontWeight="700" variant="subtitle2" color="primary">Actions</Typography></TableCell>
                  </TableRow>
                </TableHead>

                <TableBody>
                  {filteredDrugs.length === 0 ? (
                    <TableRow>
                      <TableCell colSpan={7} align="center" sx={{ py: 6 }}>
                        <Typography variant="body1" color="text.secondary" fontWeight="600">
                          No medications found matching search criteria.
                        </Typography>
                      </TableCell>
                    </TableRow>
                  ) : (
                    filteredDrugs.map((drug) => (
                      <TableRow key={drug.id} hover sx={{ transition: "background-color 0.15s ease" }}>
                        <TableCell sx={{ fontWeight: 700 }}>{drug.id}</TableCell>
                        <TableCell sx={{ fontWeight: 700 }} color="primary">{drug.drugName}</TableCell>
                        <TableCell color="secondary">{drug.genericName}</TableCell>
                        <TableCell>{drug.category}</TableCell>
                        <TableCell>{drug.dosage}</TableCell>
                        <TableCell>{drug.manufacturer || "N/A"}</TableCell>
                        <TableCell align="center">
                          <IconButton
                            color="primary"
                            onClick={() => handleOpenEdit(drug)}
                            title="Edit Medication"
                          >
                            <EditIcon />
                          </IconButton>
                          <IconButton
                            color="error"
                            onClick={() => handleOpenDelete(drug)}
                            title="Delete Medication"
                          >
                            <DeleteIcon />
                          </IconButton>
                        </TableCell>
                      </TableRow>
                    ))
                  )}
                </TableBody>
              </Table>
            </TableContainer>
          </CardContent>
        </Card>
      )}

      {/* ADD / EDIT FORM DIALOG */}
      <Dialog open={formOpen} onClose={() => setFormOpen(false)} maxWidth="md" fullWidth PaperProps={{ sx: { borderRadius: 3, border: "1px solid", borderColor: "divider" } }}>
        <form onSubmit={handleSubmit}>
          <DialogTitle fontWeight="800" sx={{ p: 3, pb: 1 }}>
            {isEditing ? "Edit Medication Entry" : "Add New Medication Entry"}
          </DialogTitle>
          <DialogContent dividers sx={{ p: 3 }}>
            <Grid container spacing={2.5}>
              <Grid item xs={12} sm={6}>
                <TextField
                  label="Drug Name *"
                  fullWidth
                  required
                  value={formData.drugName}
                  onChange={(e) => setFormData({ ...formData, drugName: e.target.value })}
                />
              </Grid>

              <Grid item xs={12} sm={6}>
                <TextField
                  label="Generic Name *"
                  fullWidth
                  required
                  value={formData.genericName}
                  onChange={(e) => setFormData({ ...formData, genericName: e.target.value })}
                />
              </Grid>

              <Grid item xs={12} sm={6}>
                <TextField
                  label="Category *"
                  fullWidth
                  required
                  value={formData.category}
                  onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                />
              </Grid>

              <Grid item xs={12} sm={6}>
                <TextField
                  label="Dosage *"
                  fullWidth
                  required
                  value={formData.dosage}
                  onChange={(e) => setFormData({ ...formData, dosage: e.target.value })}
                />
              </Grid>

              <Grid item xs={12}>
                <TextField
                  label="Manufacturer"
                  fullWidth
                  value={formData.manufacturer}
                  onChange={(e) => setFormData({ ...formData, manufacturer: e.target.value })}
                />
              </Grid>

              <Grid item xs={12}>
                <TextField
                  label="Description"
                  multiline
                  rows={2}
                  fullWidth
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                />
              </Grid>

              <Grid item xs={12}>
                <TextField
                  label="Side Effects"
                  multiline
                  rows={2}
                  fullWidth
                  value={formData.sideEffects}
                  onChange={(e) => setFormData({ ...formData, sideEffects: e.target.value })}
                />
              </Grid>

              <Grid item xs={12}>
                <TextField
                  label="Precautions"
                  multiline
                  rows={2}
                  fullWidth
                  value={formData.precautions}
                  onChange={(e) => setFormData({ ...formData, precautions: e.target.value })}
                />
              </Grid>
            </Grid>
          </DialogContent>
          <DialogActions sx={{ p: 2.5, bgcolor: "background.subtle" }}>
            <Button onClick={() => setFormOpen(false)} disabled={submitting}>
              Cancel
            </Button>
            <Button type="submit" variant="contained" color="primary" disabled={submitting} sx={{ borderRadius: 2, px: 3, fontWeight: 700 }}>
              {submitting ? "Saving..." : isEditing ? "Update Drug" : "Add Drug"}
            </Button>
          </DialogActions>
        </form>
      </Dialog>

      {/* DELETE CONFIRMATION DIALOG */}
      <Dialog open={deleteDialogOpen} onClose={() => setDeleteDialogOpen(false)} PaperProps={{ sx: { borderRadius: 3, border: "1px solid", borderColor: "divider" } }}>
        <DialogTitle color="error" fontWeight="800">
          Confirm Drug Deletion
        </DialogTitle>
        <DialogContent>
          <DialogContentText>
            Are you sure you want to remove <strong>{formData.drugName}</strong> from the master database? This action cannot be undone.
          </DialogContentText>
        </DialogContent>
        <DialogActions sx={{ p: 2.5, bgcolor: "background.subtle" }}>
          <Button onClick={() => setDeleteDialogOpen(false)} disabled={deleting}>
            Cancel
          </Button>
          <Button variant="contained" color="error" onClick={handleDeleteDrug} disabled={deleting} sx={{ borderRadius: 2, fontWeight: 700, px: 3 }}>
            {deleting ? "Deleting..." : "Delete Drug"}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}

export default DrugManagement;
