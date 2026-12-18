import { useState, useEffect, useMemo } from "react";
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
  InputAdornment,
  MenuItem,
  Paper,
  Select,
  Skeleton,
  Tab,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Tabs,
  TextField,
  Tooltip,
  Typography,
} from "@mui/material";

import SearchIcon from "@mui/icons-material/Search";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import BookmarkAddIcon from "@mui/icons-material/BookmarkAdd";
import FilterListIcon from "@mui/icons-material/FilterList";
import GridViewIcon from "@mui/icons-material/GridView";
import TableRowsIcon from "@mui/icons-material/TableRows";
import WarningAmberIcon from "@mui/icons-material/WarningAmber";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";

import { useLocation, useNavigate } from "react-router-dom";
import { useSelector } from "react-redux";
import { searchDrugs, getAllDrugs, getDrugById, explainDrug } from "../../services/drugService";
import { addToUserCabinet } from "../../services/cabinetService";

function DrugSearch() {
  const navigate = useNavigate();
  const location = useLocation();

  const { user } = useSelector((state) => state.auth);
  const userEmail = user?.email || localStorage.getItem("email") || "";

  // Query parameter from URL (e.g. from Dashboard search)
  const queryParams = new URLSearchParams(location.search);
  const initialQuery = queryParams.get("query") || "";

  const [searchTerm, setSearchTerm] = useState(initialQuery);
  const [selectedCategory, setSelectedCategory] = useState("ALL");
  const [viewMode, setViewMode] = useState("grid"); // 'grid' or 'table'

  const [drugs, setDrugs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Drug Details Modal State
  const [selectedDrug, setSelectedDrug] = useState(null);
  const [detailsOpen, setDetailsOpen] = useState(false);
  const [detailsLoading, setDetailsLoading] = useState(false);
  const [activeTab, setActiveTab] = useState(0);

  // MedIntel AI Explanation State
  const [aiExplanation, setAiExplanation] = useState("");
  const [aiLoading, setAiLoading] = useState(false);
  const [aiError, setAiError] = useState("");

  // Cabinet save feedback
  const [savedFeedback, setSavedFeedback] = useState("");

  useEffect(() => {
    fetchDrugs();
  }, []);

  const fetchDrugs = async () => {
    try {
      setLoading(true);
      setError("");
      const response = await getAllDrugs();
      setDrugs(response.data || []);
    } catch (err) {
      console.error("Failed to fetch drugs:", err);
      setError("Unable to load medications catalog from database.");
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async () => {
    if (!searchTerm.trim()) {
      fetchDrugs();
      return;
    }
    try {
      setLoading(true);
      setError("");
      const response = await searchDrugs(searchTerm.trim());
      setDrugs(response.data || []);
    } catch (err) {
      setError(err.response?.data?.message || "No matching medications found.");
      setDrugs([]);
    } finally {
      setLoading(false);
    }
  };

  // Categories list for filter dropdown
  const categories = useMemo(() => {
    const cats = new Set(drugs.map((d) => d.category).filter(Boolean));
    return ["ALL", ...Array.from(cats)];
  }, [drugs]);

  const filteredDrugs = useMemo(() => {
    return drugs.filter((drug) => {
      const matchesCategory =
        selectedCategory === "ALL" || drug.category === selectedCategory;
      const matchesSearch =
        !searchTerm ||
        drug.drugName?.toLowerCase().includes(searchTerm.toLowerCase()) ||
        drug.genericName?.toLowerCase().includes(searchTerm.toLowerCase()) ||
        drug.category?.toLowerCase().includes(searchTerm.toLowerCase());
      return matchesCategory && matchesSearch;
    });
  }, [drugs, selectedCategory, searchTerm]);

  const handleOpenDetails = async (drugId) => {
    try {
      setDetailsLoading(true);
      setAiExplanation("");
      setAiError("");
      setSavedFeedback("");
      setActiveTab(0);
      const response = await getDrugById(drugId);
      setSelectedDrug(response.data);
      setDetailsOpen(true);
    } catch (err) {
      alert("Unable to fetch drug details.");
    } finally {
      setDetailsLoading(false);
    }
  };

  const handleExplainDrug = async (drugId) => {
    try {
      setAiLoading(true);
      setAiError("");
      setAiExplanation("");
      const response = await explainDrug(drugId);
      setAiExplanation(response.data);
      setActiveTab(1); // Switch to AI tab in details modal
    } catch (err) {
      setAiError("MedIntel AI is temporarily unavailable. Please try again.");
    } finally {
      setAiLoading(false);
    }
  };

  const handleSaveToCabinet = async (drug) => {
    if (!userEmail) {
      alert("Please log in to save medications to your cabinet.");
      return;
    }
    try {
      setSavedFeedback("");
      await addToUserCabinet({
        userEmail: userEmail,
        drugId: drug.id,
        drugName: drug.drugName,
        genericName: drug.genericName,
        category: drug.category,
        dosage: drug.dosage,
        notes: drug.description || "Saved from medication search.",
      });
      setSavedFeedback(`✔ ${drug.drugName} saved to your Personal Cabinet!`);
    } catch (err) {
      alert(err.response?.data?.message || "Failed to save to cabinet.");
    }
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1400, mx: "auto" }}>
      {/* HEADER SECTION */}
      <Box sx={{ mb: 4 }}>
        <Typography variant="h4" fontWeight="800" color="primary" gutterBottom>
          Medication Catalog & Intelligence
        </Typography>
        <Typography variant="body1" color="text.secondary">
          Search verified pharmaceutical entries, review side effects, precautions, and generate MedIntel AI safety explanations.
        </Typography>
      </Box>

      {/* SEARCH AND FILTER BAR */}
      <Paper elevation={0} sx={{ p: { xs: 2, sm: 3 }, borderRadius: 3, mb: 4, border: "1px solid", borderColor: "divider" }}>
        <Grid container spacing={2} alignItems="center">
          <Grid item xs={12} md={6}>
            <TextField
              fullWidth
              placeholder="Search by brand name, generic name, or active ingredient..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleSearch()}
              InputProps={{
                startAdornment: (
                  <InputAdornment position="start">
                    <SearchIcon color="primary" />
                  </InputAdornment>
                ),
              }}
            />
          </Grid>

          <Grid item xs={12} sm={6} md={3}>
            <Box sx={{ display: "flex", alignItems: "center" }}>
              <FilterListIcon color="action" sx={{ mr: 1 }} />
              <Select
                fullWidth
                value={selectedCategory}
                onChange={(e) => setSelectedCategory(e.target.value)}
                displayEmpty
              >
                {categories.map((cat) => (
                  <MenuItem key={cat} value={cat}>
                    {cat === "ALL" ? "All Categories" : cat}
                  </MenuItem>
                ))}
              </Select>
            </Box>
          </Grid>

          <Grid item xs={12} sm={6} md={3} sx={{ display: "flex", justifyContent: "flex-end", gap: 1 }}>
            <Button variant="contained" color="primary" onClick={handleSearch} sx={{ px: 3 }}>
              Search
            </Button>
            <IconButton
              color={viewMode === "grid" ? "primary" : "default"}
              onClick={() => setViewMode("grid")}
              aria-label="Grid view"
            >
              <GridViewIcon />
            </IconButton>
            <IconButton
              color={viewMode === "table" ? "primary" : "default"}
              onClick={() => setViewMode("table")}
              aria-label="Table view"
            >
              <TableRowsIcon />
            </IconButton>
          </Grid>
        </Grid>
      </Paper>

      {error && <Alert severity="error" sx={{ mb: 3 }}>{error}</Alert>}

      {/* DRUGS CATALOG DISPLAY */}
      {loading ? (
        <Grid container spacing={3}>
          {[1, 2, 3, 4, 5, 6].map((i) => (
            <Grid item xs={12} sm={6} md={4} key={i}>
              <Skeleton variant="rounded" height={240} sx={{ borderRadius: 3 }} />
            </Grid>
          ))}
        </Grid>
      ) : filteredDrugs.length === 0 ? (
        <Paper elevation={0} sx={{ p: 6, textAlign: "center", borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
          <Typography variant="h6" color="text.secondary">No matching medications found.</Typography>
        </Paper>
      ) : viewMode === "table" ? (
        <Paper elevation={0} sx={{ borderRadius: 3, border: "1px solid", borderColor: "divider", overflow: "hidden" }}>
          <TableContainer>
            <Table>
              <TableHead sx={{ bgcolor: "background.subtle" }}>
                <TableRow>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Medication Name</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Generic Name</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Category</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Standard Dosage</Typography></TableCell>
                  <TableCell align="right"><Typography fontWeight="700" variant="subtitle2" color="primary">Actions</Typography></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {filteredDrugs.map((drug) => (
                  <TableRow key={drug.id} hover sx={{ transition: "background-color 0.15s ease" }}>
                    <TableCell>
                      <Typography fontWeight="700">{drug.drugName}</Typography>
                      {drug.manufacturer && (
                        <Typography variant="caption" color="text.secondary">
                          {drug.manufacturer}
                        </Typography>
                      )}
                    </TableCell>
                    <TableCell>
                      <Typography variant="body2" color="secondary.main" fontWeight="600">
                        {drug.genericName || "—"}
                      </Typography>
                    </TableCell>
                    <TableCell>
                      <Chip label={drug.category || "General"} size="small" color="primary" variant="outlined" />
                    </TableCell>
                    <TableCell>
                      <Typography variant="body2">{drug.dosage || "N/A"}</Typography>
                    </TableCell>
                    <TableCell align="right">
                      <Box sx={{ display: "flex", justifyContent: "flex-end", alignItems: "center", gap: 0.5 }}>
                        <Button
                          size="small"
                          variant="outlined"
                          onClick={() => handleOpenDetails(drug.id)}
                          sx={{ textTransform: "none", fontWeight: 600, borderRadius: 2 }}
                        >
                          Details
                        </Button>
                        <Tooltip title="Ask MedIntel AI">
                          <IconButton
                            size="small"
                            color="secondary"
                            onClick={() => {
                              handleOpenDetails(drug.id);
                              handleExplainDrug(drug.id);
                            }}
                          >
                            <SmartToyIcon fontSize="small" />
                          </IconButton>
                        </Tooltip>
                        <Tooltip title="Check Interaction">
                          <IconButton
                            size="small"
                            color="warning"
                            onClick={() => navigate(`/interactions?drug1=${encodeURIComponent(drug.drugName)}`)}
                          >
                            <CompareArrowsIcon fontSize="small" />
                          </IconButton>
                        </Tooltip>
                        <Tooltip title="Save to Cabinet">
                          <IconButton
                            size="small"
                            color="info"
                            onClick={() => handleSaveToCabinet(drug)}
                          >
                            <BookmarkAddIcon fontSize="small" />
                          </IconButton>
                        </Tooltip>
                      </Box>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </Paper>
      ) : (
        <Grid container spacing={3}>
          {filteredDrugs.map((drug) => (
            <Grid item xs={12} sm={6} md={4} key={drug.id}>
              <Card
                elevation={0}
                sx={{
                  height: "100%",
                  display: "flex",
                  flexDirection: "column",
                  justifyContent: "space-between",
                  borderRadius: 3,
                  border: "1px solid",
                  borderColor: "divider",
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
                      {drug.drugName}
                    </Typography>
                    <Chip label={drug.category || "General"} size="small" color="primary" variant="outlined" />
                  </Box>

                  <Typography variant="subtitle2" color="secondary.main" fontWeight="600" gutterBottom>
                    Generic: {drug.genericName}
                  </Typography>

                  <Divider sx={{ my: 1.5 }} />

                  <Typography variant="body2" color="text.secondary" sx={{ mb: 0.5 }}>
                    <strong>Manufacturer:</strong> {drug.manufacturer || "N/A"}
                  </Typography>
                  <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                    <strong>Standard Dosage:</strong> {drug.dosage || "N/A"}
                  </Typography>

                  <Typography variant="body2" color="text.secondary" sx={{ display: "-webkit-box", WebkitLineClamp: 2, WebkitBoxOrient: "vertical", overflow: "hidden" }}>
                    {drug.description || "No description provided."}
                  </Typography>
                </CardContent>

                {/* CARD ACTIONS */}
                <Box sx={{ p: 2, pt: 0, display: "flex", flexDirection: "column", gap: 1 }}>
                  <Button
                    variant="contained"
                    fullWidth
                    onClick={() => handleOpenDetails(drug.id)}
                  >
                    View Complete Details
                  </Button>

                  <Box sx={{ display: "flex", gap: 1 }}>
                    <Button
                      variant="outlined"
                      color="secondary"
                      size="small"
                      fullWidth
                      startIcon={<SmartToyIcon />}
                      onClick={() => {
                        handleOpenDetails(drug.id);
                        handleExplainDrug(drug.id);
                      }}
                    >
                      Ask MedIntel AI
                    </Button>
                    <Tooltip title="Check Interaction">
                      <IconButton
                        color="warning"
                        onClick={() => navigate(`/interactions?drug1=${encodeURIComponent(drug.drugName)}`)}
                      >
                        <CompareArrowsIcon />
                      </IconButton>
                    </Tooltip>
                    <Tooltip title="Save to Cabinet">
                      <IconButton
                        color="info"
                        onClick={() => handleSaveToCabinet(drug)}
                      >
                        <BookmarkAddIcon />
                      </IconButton>
                    </Tooltip>
                  </Box>
                </Box>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}

      {/* MEDICATION DETAILS MODAL */}
      <Dialog open={detailsOpen} onClose={() => setDetailsOpen(false)} maxWidth="md" fullWidth PaperProps={{ sx: { borderRadius: 3, border: "1px solid", borderColor: "divider" } }}>
        {selectedDrug && (
          <>
            <DialogTitle sx={{ p: 3, pb: 1 }}>
              <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
                <Box>
                  <Typography variant="h4" fontWeight="800" color="primary">
                    {selectedDrug.drugName}
                  </Typography>
                  <Typography variant="subtitle1" color="secondary.main" fontWeight="600">
                    Generic: {selectedDrug.genericName}
                  </Typography>
                </Box>
                <Chip label="Verified Database Record" color="success" size="small" icon={<CheckCircleIcon />} />
              </Box>

              <Tabs value={activeTab} onChange={(e, v) => setActiveTab(v)} sx={{ mt: 2 }}>
                <Tab label="Overview & Details" />
                <Tab label="🤖 MedIntel AI Analysis" />
              </Tabs>
            </DialogTitle>

            <DialogContent dividers sx={{ p: 3 }}>
              {savedFeedback && <Alert severity="success" sx={{ mb: 2 }}>{savedFeedback}</Alert>}

              {activeTab === 0 && (
                <Grid container spacing={2}>
                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">Manufacturer</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.manufacturer || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">Category</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.category || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">Standard Dosage</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.dosage || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">PubChem CID</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.pubchemCid || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">ATC Classification Code</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.canonicalAtc || selectedDrug.atcCodes || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">Parent Drug / Enantiomer</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.parentDrugName || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5 }}>
                      <Typography variant="caption" color="text.secondary" fontWeight="700">Stereochemistry & Isomer Context</Typography>
                      <Typography variant="body1" fontWeight="700">{selectedDrug.stereochemistry || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12}>
                    <Typography variant="subtitle2" fontWeight="700" gutterBottom sx={{ mt: 1 }}>Description</Typography>
                    <Typography variant="body2">{selectedDrug.description || "Information not available in current dataset."}</Typography>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5, bgcolor: "warning.subtle" }}>
                      <Typography variant="subtitle2" fontWeight="700" color="warning.dark" gutterBottom>Common Side Effects</Typography>
                      <Typography variant="body2">{selectedDrug.sideEffects || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>

                  <Grid item xs={12} sm={6}>
                    <Paper variant="outlined" sx={{ p: 2, borderRadius: 2.5, bgcolor: "error.subtle" }}>
                      <Typography variant="subtitle2" fontWeight="700" color="error.dark" gutterBottom>Important Precautions</Typography>
                      <Typography variant="body2">{selectedDrug.precautions || "Information not available in current dataset."}</Typography>
                    </Paper>
                  </Grid>
                </Grid>
              )}

              {activeTab === 1 && (
                <Box>
                  {aiLoading ? (
                    <Box sx={{ p: 4, textAlign: "center" }}>
                      <CircularProgress color="secondary" />
                      <Typography variant="body1" sx={{ mt: 2, fontWeight: 600 }}>
                        MedIntel AI is analyzing {selectedDrug.drugName} safety context...
                      </Typography>
                    </Box>
                  ) : aiError ? (
                    <Alert severity="error">{aiError}</Alert>
                  ) : aiExplanation ? (
                    <Paper elevation={0} sx={{ p: 3, borderRadius: 3, bgcolor: "secondary.subtle", border: "1px solid", borderColor: "secondary.main" }}>
                      <Typography variant="body1" sx={{ whiteSpace: "pre-line", lineHeight: 1.8 }}>
                        {aiExplanation}
                      </Typography>
                      <Divider sx={{ my: 2 }} />
                      <Typography variant="caption" color="text.secondary" sx={{ display: "flex", alignItems: "center" }}>
                        <WarningAmberIcon sx={{ mr: 1, fontSize: 18 }} />
                        Educational guidance generated by MedIntel AI. Does not replace professional medical advice.
                      </Typography>
                    </Paper>
                  ) : (
                    <Box sx={{ textAlign: "center", py: 4 }}>
                      <Button
                        variant="contained"
                        color="secondary"
                        size="large"
                        startIcon={<SmartToyIcon />}
                        onClick={() => handleExplainDrug(selectedDrug.id)}
                      >
                        Generate MedIntel AI Explanation
                      </Button>
                    </Box>
                  )}
                </Box>
              )}
            </DialogContent>

            {/* STICKY ACTION PANEL */}
            <DialogActions sx={{ p: 2.5, justifyContent: "space-between", bgcolor: "background.subtle" }}>
              <Box sx={{ display: "flex", gap: 1 }}>
                <Button
                  variant="outlined"
                  color="secondary"
                  startIcon={<SmartToyIcon />}
                  onClick={() => handleExplainDrug(selectedDrug.id)}
                  disabled={aiLoading}
                >
                  Explain with MedIntel AI
                </Button>
                <Button
                  variant="outlined"
                  color="warning"
                  startIcon={<CompareArrowsIcon />}
                  onClick={() => {
                    setDetailsOpen(false);
                    navigate(`/interactions?drug1=${encodeURIComponent(selectedDrug.drugName)}`);
                  }}
                >
                  Check Interaction
                </Button>
                <Button
                  variant="outlined"
                  color="info"
                  startIcon={<BookmarkAddIcon />}
                  onClick={() => handleSaveToCabinet(selectedDrug)}
                >
                  Save to Cabinet
                </Button>
              </Box>
              <Button onClick={() => setDetailsOpen(false)}>Close</Button>
            </DialogActions>
          </>
        )}
      </Dialog>
    </Box>
  );
}

export default DrugSearch;