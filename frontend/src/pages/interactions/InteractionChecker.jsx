import { useState, useEffect } from "react";
import {
  Alert,
  AlertTitle,
  Autocomplete,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Divider,
  Grid,
  IconButton,
  Paper,
  Stack,
  TextField,
  Tooltip,
  Typography,
} from "@mui/material";

import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import LocalHospitalIcon from "@mui/icons-material/LocalHospital";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";
import WarningAmberIcon from "@mui/icons-material/WarningAmber";
import InfoIcon from "@mui/icons-material/Info";
import ReportProblemIcon from "@mui/icons-material/ReportProblem";
import MedicationIcon from "@mui/icons-material/Medication";
import OpenInNewIcon from "@mui/icons-material/OpenInNew";
import ReplayIcon from "@mui/icons-material/Replay";
import StorageIcon from "@mui/icons-material/Storage";
import ShieldOutlinedIcon from "@mui/icons-material/ShieldOutlined";
import VerifiedOutlinedIcon from "@mui/icons-material/VerifiedOutlined";

import { useLocation } from "react-router-dom";
import { checkDrugInteraction, explainDrugInteraction } from "../../services/interactionService";
import { getDrugNames } from "../../services/drugService";

const POPULAR_DRUGS = [
  "Aspirin",
  "Warfarin",
  "Naproxen",
  "Cyclosporine",
  "Paracetamol",
  "Ibuprofen",
  "(R)-warfarin",
  "(S)-Warfarin",
  "Lisinopril",
  "Metformin",
  "Atorvastatin",
  "Omeprazole",
  "Amoxicillin",
  "Acetaminophen",
];

const SUGGESTED_PAIRS = [
  { label: "Aspirin + Warfarin", d1: "Aspirin", d2: "Warfarin", risk: "High Risk (FDA Boxed Warning)", color: "error" },
  { label: "Naproxen + Cyclosporine", d1: "Naproxen", d2: "Cyclosporine", risk: "High Risk (Nephrotoxicity)", color: "error" },
  { label: "Paracetamol + Ibuprofen", d1: "Paracetamol", d2: "Ibuprofen", risk: "Clinical Precaution", color: "warning" },
  { label: "Warfarin + (R)-warfarin", d1: "Warfarin", d2: "(R)-warfarin", risk: "Stereoisomers", color: "warning" },
  { label: "Amoxicillin + Acetaminophen", d1: "Amoxicillin", d2: "Acetaminophen", risk: "No Online Warning", color: "info" },
];

function InteractionChecker() {
  const location = useLocation();
  const queryParams = new URLSearchParams(location.search);
  const initialDrug1 = queryParams.get("drug1") || "";
  const initialDrug2 = queryParams.get("drug2") || "";

  const [availableDrugNames, setAvailableDrugNames] = useState(POPULAR_DRUGS);
  const [drug1, setDrug1] = useState(initialDrug1);
  const [drug2, setDrug2] = useState(initialDrug2);
  const [checkResult, setCheckResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [explanation, setExplanation] = useState("");
  const [aiLoading, setAiLoading] = useState(false);
  const [aiError, setAiError] = useState("");

  useEffect(() => {
    loadDrugCatalog();
    if (initialDrug1 && initialDrug2) {
      handleCheckInteraction(initialDrug1, initialDrug2);
    }
  }, []);

  const loadDrugCatalog = async () => {
    try {
      const res = await getDrugNames();
      if (res?.data && Array.isArray(res.data)) {
        const names = res.data.map((d) => d.drugName).filter(Boolean);
        const uniqueNames = Array.from(new Set([...POPULAR_DRUGS, ...names]));
        setAvailableDrugNames(uniqueNames);
      }
    } catch (e) {
      console.warn("Failed to prefetch drug names, using standard list:", e);
    }
  };

  const handleCheckInteraction = async (overrideDrug1, overrideDrug2) => {
    const d1 = (overrideDrug1 !== undefined ? overrideDrug1 : drug1).trim();
    const d2 = (overrideDrug2 !== undefined ? overrideDrug2 : drug2).trim();

    if (!d1 || !d2) {
      setError("Please specify both medications to evaluate interactions.");
      setCheckResult(null);
      setExplanation("");
      return;
    }

    try {
      setLoading(true);
      setError("");
      setCheckResult(null);
      setExplanation("");
      setAiError("");

      const response = await checkDrugInteraction(d1, d2);
      setCheckResult(response.data);
    } catch (err) {
      setCheckResult(null);
      setExplanation("");
      setError(
        err.response?.data?.message ||
          "Failed to retrieve interaction evidence from medical services. Please check network connectivity."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleAIExplanation = async () => {
    if (!drug1.trim() || !drug2.trim()) {
      setError("Please enter both drug names.");
      return;
    }

    try {
      setAiLoading(true);
      setAiError("");
      setExplanation("");

      const response = await explainDrugInteraction(drug1.trim(), drug2.trim());
      setExplanation(response.data);
    } catch (err) {
      setExplanation("");
      setAiError("MedIntel AI is temporarily unavailable. Please try again.");
    } finally {
      setAiLoading(false);
    }
  };

  const handleSwapDrugs = () => {
    const temp1 = drug1;
    const temp2 = drug2;
    setDrug1(temp2);
    setDrug2(temp1);
    if (temp1.trim() && temp2.trim()) {
      handleCheckInteraction(temp2, temp1);
    }
  };

  const handleApplyPresetPair = (p1, p2) => {
    setDrug1(p1);
    setDrug2(p2);
    handleCheckInteraction(p1, p2);
  };

  const getSeverityColor = (sev) => {
    if (!sev) return "default";
    const lower = sev.toLowerCase();
    if (lower.includes("high") || lower.includes("severe") || lower.includes("major")) return "error";
    if (lower.includes("moderate") || lower.includes("medium")) return "warning";
    if (lower.includes("low") || lower.includes("minor")) return "info";
    return "success";
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1200, mx: "auto", pb: 6 }}>
      {/* PAGE HEADER */}
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: "flex", alignItems: "center", gap: 1.5, mb: 1 }}>
          <Box
            sx={{
              display: "flex",
              p: 1.25,
              borderRadius: 2.5,
              bgcolor: (theme) => theme.palette.mode === "dark" ? "rgba(56, 189, 248, 0.12)" : "rgba(2, 132, 199, 0.08)",
              color: "primary.main",
            }}
          >
            <CompareArrowsIcon sx={{ fontSize: 32 }} />
          </Box>
          <Box>
            <Typography variant="h4" fontWeight="800" color="text.primary">
              Drug Interaction Checker
            </Typography>
            <Typography variant="body2" color="text.secondary">
              Cross-reference medications against live U.S. FDA Drug Labeling (openFDA), DailyMed SPL, and MedlinePlus.
            </Typography>
          </Box>
        </Box>
      </Box>

      {/* QUICK PRESET PAIRS BAR */}
      <Card elevation={0} sx={{ p: 2, mb: 3 }}>
        <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", flexWrap: "wrap", gap: 1.5 }}>
          <Typography variant="caption" fontWeight="700" color="text.secondary" sx={{ textTransform: "uppercase", letterSpacing: "0.05em" }}>
            Suggested Test Pairs
          </Typography>
          <Stack direction="row" spacing={1} flexWrap="wrap" useFlexGap sx={{ gap: 1 }}>
            {SUGGESTED_PAIRS.map((pair, idx) => (
              <Chip
                key={idx}
                size="small"
                label={`${pair.label} • ${pair.risk}`}
                color={pair.color}
                variant="outlined"
                onClick={() => handleApplyPresetPair(pair.d1, pair.d2)}
                clickable
                sx={{
                  fontWeight: 600,
                  fontSize: "0.75rem",
                  "&:hover": {
                    bgcolor: (theme) => theme.palette.mode === "dark" ? "rgba(255,255,255,0.06)" : "rgba(0,0,0,0.04)",
                  },
                }}
              />
            ))}
          </Stack>
        </Box>
      </Card>

      {/* TWO-MEDICATION SELECTOR CARD */}
      <Card elevation={0} sx={{ p: { xs: 2.5, sm: 3.5 }, mb: 4 }}>
        <Box sx={{ mb: 2.5 }}>
          <Typography variant="h6" fontWeight="700" color="text.primary">
            Compare Two Medications
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Select or enter active substances to check for documented contraindications, boxed warnings, and clinical interactions.
          </Typography>
        </Box>

        {/* BALANCED TWO-PANEL SELECTOR WITH FLUSH SWAP BUTTON */}
        <Box
          sx={{
            display: "flex",
            flexDirection: { xs: "column", md: "row" },
            alignItems: "center",
            gap: { xs: 1.5, md: 2 },
            position: "relative",
          }}
        >
          {/* MEDICATION 1 PANEL */}
          <Box
            sx={{
              flex: 1,
              width: "100%",
              p: 2.5,
              borderRadius: 2.5,
              border: "1px solid",
              borderColor: "divider",
              bgcolor: (theme) => theme.palette.mode === "dark" ? "rgba(255, 255, 255, 0.02)" : "rgba(0, 0, 0, 0.01)",
              transition: "border-color 0.15s ease",
              "&:focus-within": {
                borderColor: "primary.main",
              },
            }}
          >
            <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 1.5 }}>
              <Typography variant="caption" fontWeight="700" color="primary" sx={{ display: "flex", alignItems: "center", gap: 0.5, letterSpacing: "0.05em" }}>
                <MedicationIcon sx={{ fontSize: 16 }} />
                MEDICATION 1
              </Typography>
              {drug1 && (
                <Chip
                  size="small"
                  label="Selected"
                  color="primary"
                  variant="outlined"
                  sx={{ height: 20, fontSize: "0.6875rem" }}
                />
              )}
            </Box>

            <Autocomplete
              freeSolo
              options={availableDrugNames}
              value={drug1}
              onInputChange={(_event, newInputValue) => setDrug1(newInputValue)}
              onChange={(_event, newValue) => setDrug1(newValue || "")}
              renderInput={(params) => (
                <TextField
                  {...params}
                  fullWidth
                  placeholder="Enter first medication (e.g., Aspirin, Warfarin)"
                  aria-label="First medication"
                />
              )}
            />
          </Box>

          {/* SWAP MEDICATIONS CONTROL */}
          <Box
            sx={{
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              flexShrink: 0,
              zIndex: 2,
            }}
          >
            <Tooltip title="Swap medications">
              <IconButton
                type="button"
                onClick={handleSwapDrugs}
                aria-label="Swap medications"
                sx={{
                  width: 44,
                  height: 44,
                  borderRadius: "50%",
                  border: "1px solid",
                  borderColor: "divider",
                  bgcolor: "background.paper",
                  color: "text.primary",
                  boxShadow: (theme) => theme.palette.mode === "dark" ? "0 2px 8px rgba(0,0,0,0.4)" : "0 2px 6px rgba(0,0,0,0.06)",
                  transition: "all 0.2s ease",
                  "&:hover": {
                    transform: "rotate(180deg)",
                    borderColor: "primary.main",
                    color: "primary.main",
                    bgcolor: (theme) => theme.palette.mode === "dark" ? "rgba(56, 189, 248, 0.08)" : "rgba(2, 132, 199, 0.06)",
                  },
                  "&:focus-visible": {
                    outline: (theme) => `2px solid ${theme.palette.primary.main}`,
                    outlineOffset: 2,
                  },
                }}
              >
                <CompareArrowsIcon sx={{ fontSize: 22 }} />
              </IconButton>
            </Tooltip>
          </Box>

          {/* MEDICATION 2 PANEL */}
          <Box
            sx={{
              flex: 1,
              width: "100%",
              p: 2.5,
              borderRadius: 2.5,
              border: "1px solid",
              borderColor: "divider",
              bgcolor: (theme) => theme.palette.mode === "dark" ? "rgba(255, 255, 255, 0.02)" : "rgba(0, 0, 0, 0.01)",
              transition: "border-color 0.15s ease",
              "&:focus-within": {
                borderColor: "secondary.main",
              },
            }}
          >
            <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 1.5 }}>
              <Typography variant="caption" fontWeight="700" color="secondary" sx={{ display: "flex", alignItems: "center", gap: 0.5, letterSpacing: "0.05em" }}>
                <MedicationIcon sx={{ fontSize: 16 }} />
                MEDICATION 2
              </Typography>
              {drug2 && (
                <Chip
                  size="small"
                  label="Selected"
                  color="secondary"
                  variant="outlined"
                  sx={{ height: 20, fontSize: "0.6875rem" }}
                />
              )}
            </Box>

            <Autocomplete
              freeSolo
              options={availableDrugNames}
              value={drug2}
              onInputChange={(_event, newInputValue) => setDrug2(newInputValue)}
              onChange={(_event, newValue) => setDrug2(newValue || "")}
              renderInput={(params) => (
                <TextField
                  {...params}
                  fullWidth
                  placeholder="Enter second medication (e.g., Warfarin, Ibuprofen)"
                  aria-label="Second medication"
                />
              )}
            />
          </Box>
        </Box>

        {/* ACTION BUTTON */}
        <Box sx={{ mt: 3, display: "flex", justifyContent: "flex-end" }}>
          <Button
            variant="contained"
            color="primary"
            size="large"
            onClick={() => handleCheckInteraction()}
            disabled={loading || !drug1.trim() || !drug2.trim()}
            startIcon={loading ? <CircularProgress size={20} color="inherit" /> : <CompareArrowsIcon />}
            sx={{ px: 4, py: 1.25, fontWeight: 700 }}
          >
            {loading ? "Evaluating Evidence..." : "Check Interaction"}
          </Button>
        </Box>

        {error && (
          <Alert
            severity="warning"
            sx={{ mt: 3 }}
            action={
              <Button color="inherit" size="small" startIcon={<ReplayIcon />} onClick={() => handleCheckInteraction()}>
                Retry
              </Button>
            }
          >
            {error}
          </Alert>
        )}
      </Card>

      {/* LOADING STATE */}
      {loading && (
        <Card elevation={0} sx={{ p: 4, textAlign: "center", mb: 4 }}>
          <CircularProgress size={36} color="primary" sx={{ mb: 2 }} />
          <Typography variant="h6" fontWeight="700">
            Consulting Live Medical Registries...
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5, maxWidth: 600, mx: "auto" }}>
            Retrieving official structured labeling from U.S. FDA Drug Labeling (openFDA), NLM DailyMed, and NLM MedlinePlus Connect.
          </Typography>
        </Card>
      )}

      {/* RESULTS PRESENTATION */}
      {!loading && checkResult && (
        <Box sx={{ mb: 4 }}>
          {(() => {
            const state = checkResult.statusState;

            // 1. STEREOCHEMICAL RELATIONSHIP
            if (state === "STEREOCHEMICAL_RELATIONSHIP") {
              return (
                <Alert
                  severity="warning"
                  icon={<WarningAmberIcon sx={{ fontSize: 28 }} />}
                  sx={{ p: 3, mb: 3 }}
                >
                  <AlertTitle sx={{ fontWeight: 800, fontSize: "1.1rem" }}>
                    {checkResult.message || "Stereochemical Relationship Detected"}
                  </AlertTitle>
                  <Typography variant="body2" sx={{ mt: 0.5, lineHeight: 1.6 }}>
                    {checkResult.warningNote}
                  </Typography>
                </Alert>
              );
            }

            // 2. DRUG IDENTITY AMBIGUOUS
            if (state === "DRUG_IDENTITY_AMBIGUOUS") {
              return (
                <Alert
                  severity="warning"
                  icon={<WarningAmberIcon sx={{ fontSize: 28 }} />}
                  sx={{ p: 3, mb: 3 }}
                >
                  <AlertTitle sx={{ fontWeight: 800, fontSize: "1.1rem" }}>
                    Medication Name Ambiguous
                  </AlertTitle>
                  <Typography variant="body2" sx={{ mt: 0.5, lineHeight: 1.6 }}>
                    {checkResult.warningNote || checkResult.limitations}
                  </Typography>
                </Alert>
              );
            }

            // 3. DRUG NOT FOUND / NOT RECOGNIZED
            if (state === "DRUG_NOT_FOUND" || state === "DRUG_NOT_RECOGNIZED") {
              return (
                <Alert
                  severity="error"
                  icon={<ReportProblemIcon sx={{ fontSize: 28 }} />}
                  sx={{ p: 3, mb: 3 }}
                >
                  <AlertTitle sx={{ fontWeight: 800, fontSize: "1.1rem" }}>
                    {checkResult.message || "Medication Not Recognized"}
                  </AlertTitle>
                  <Typography variant="body2" sx={{ mt: 0.5, lineHeight: 1.6 }}>
                    {checkResult.warningNote || "One or both medications could not be verified in official online registries or catalog."}
                  </Typography>
                </Alert>
              );
            }

            // 4. SOURCE UNAVAILABLE
            if (state === "SOURCE_UNAVAILABLE") {
              return (
                <Alert
                  severity="error"
                  icon={<ReportProblemIcon sx={{ fontSize: 28 }} />}
                  sx={{ p: 3, mb: 3 }}
                  action={
                    <Button color="inherit" size="small" startIcon={<ReplayIcon />} onClick={() => handleCheckInteraction()}>
                      Retry
                    </Button>
                  }
                >
                  <AlertTitle sx={{ fontWeight: 800, fontSize: "1.1rem" }}>
                    External Medical Sources Unavailable
                  </AlertTitle>
                  <Typography variant="body2" sx={{ mt: 0.5, lineHeight: 1.6 }}>
                    {checkResult.limitations || "External medical labeling services could not be reached. Please check connectivity and retry."}
                  </Typography>
                </Alert>
              );
            }

            // 5. NO RELEVANT EVIDENCE FOUND / NO VERIFIED INTERACTION
            if (state === "NO_RELEVANT_EVIDENCE_FOUND" || state === "NO_VERIFIED_INTERACTION") {
              const hasInternalDb = checkResult.internalDatasetComparison?.dbInteractionFound;
              return (
                <Stack spacing={3}>
                  <Alert
                    severity="info"
                    icon={<InfoIcon sx={{ fontSize: 28 }} />}
                    sx={{ p: 3 }}
                  >
                    <AlertTitle sx={{ fontWeight: 800, fontSize: "1.1rem" }}>
                      No Verified Interaction Record in Official Labeling
                    </AlertTitle>
                    <Typography variant="body2" sx={{ mt: 0.5, lineHeight: 1.6 }}>
                      Authoritative online sources (U.S. FDA Drug Labeling, DailyMed, MedlinePlus) returned no specific interaction record for <strong>{checkResult.drug1}</strong> and <strong>{checkResult.drug2}</strong>.
                    </Typography>
                    <Divider sx={{ my: 1.5 }} />
                    <Typography variant="caption" color="text.secondary" sx={{ display: "block", fontWeight: 600 }}>
                      ⚠️ <strong>IMPORTANT CLINICAL LIMITATION:</strong> The absence of an online labeling record does NOT prove that these medications are safe to combine or free of interaction risk. Always verify with a prescribing physician or pharmacist.
                    </Typography>
                  </Alert>

                  {/* INTERNAL DATASET REFERENCE COMPARISON */}
                  {hasInternalDb && checkResult.interaction && (
                    <Card elevation={0} sx={{ p: 3, borderStyle: "dashed" }}>
                      <Box sx={{ display: "flex", alignItems: "center", gap: 1, mb: 1 }}>
                        <StorageIcon color="primary" sx={{ fontSize: 20 }} />
                        <Typography variant="subtitle2" fontWeight="700">
                          Historical MedIntel Database Reference (PostgreSQL Baseline)
                        </Typography>
                      </Box>
                      <Typography variant="caption" color="text.secondary" display="block" sx={{ mb: 1.5 }}>
                        Provenance: Internal MedIntel Verified Dataset
                      </Typography>
                      <Typography variant="body2" sx={{ mb: 1 }}>
                        <strong>Interaction:</strong> {checkResult.interaction.interaction}
                      </Typography>
                      <Typography variant="body2" sx={{ mb: 1 }}>
                        <strong>Severity in Database:</strong>{" "}
                        <Chip size="small" label={checkResult.interaction.severity} color={getSeverityColor(checkResult.interaction.severity)} />
                      </Typography>
                      <Typography variant="body2">
                        <strong>Recommendation:</strong> {checkResult.interaction.recommendation}
                      </Typography>
                    </Card>
                  )}
                </Stack>
              );
            }

            // 6. EVIDENCE FOUND (INTERACTION VERIFIED)
            const severityDisplay = checkResult.sourceSupportedSeverity || checkResult.interaction?.severity || "Unspecified / Clinical Monitoring Advised";

            return (
              <Stack spacing={3}>
                <Card elevation={0} sx={{ p: { xs: 2.5, sm: 3.5 } }}>
                  {/* HEADER STATUS */}
                  <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", flexWrap: "wrap", gap: 2, mb: 2 }}>
                    <Box sx={{ display: "flex", alignItems: "center", gap: 1.5 }}>
                      <VerifiedOutlinedIcon color="primary" sx={{ fontSize: 32 }} />
                      <Box>
                        <Typography variant="h6" fontWeight="800">
                          Verified Medical Evidence Retrieved
                        </Typography>
                        <Typography variant="caption" color="text.secondary">
                          Sources: U.S. FDA Drug Labeling (openFDA) • NLM DailyMed • MedlinePlus
                        </Typography>
                      </Box>
                    </Box>

                    <Chip
                      label={`Severity: ${severityDisplay}`}
                      color={getSeverityColor(severityDisplay)}
                      sx={{ fontWeight: 700, px: 1 }}
                    />
                  </Box>

                  <Divider sx={{ my: 2 }} />

                  {/* SUMMARY COMPARISON STRIP */}
                  <Box
                    sx={{
                      p: 2,
                      bgcolor: "background.subtle",
                      borderRadius: 2,
                      mb: 3,
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "space-around",
                      flexWrap: "wrap",
                      gap: 2,
                    }}
                  >
                    <Typography variant="subtitle1" fontWeight="700" color="primary">
                      {checkResult.drug1}
                    </Typography>
                    <Chip
                      icon={<CompareArrowsIcon />}
                      label={severityDisplay}
                      color={getSeverityColor(severityDisplay)}
                      variant="outlined"
                      size="small"
                      sx={{ fontWeight: 700 }}
                    />
                    <Typography variant="subtitle1" fontWeight="700" color="secondary">
                      {checkResult.drug2}
                    </Typography>
                  </Box>

                  {/* OFFICIAL FDA WARNINGS & CONTRAINDICATIONS */}
                  {checkResult.warnings && checkResult.warnings.length > 0 && (
                    <Box sx={{ mb: 3 }}>
                      <Typography variant="subtitle2" fontWeight="700" color="error.main" sx={{ mb: 1, display: "flex", alignItems: "center", gap: 0.5 }}>
                        <WarningAmberIcon sx={{ fontSize: 18 }} />
                        Official FDA Warnings & Contraindications
                      </Typography>
                      <Stack spacing={1}>
                        {checkResult.warnings.map((w, idx) => (
                          <Alert severity="error" key={idx} sx={{ fontWeight: 500 }}>
                            {w}
                          </Alert>
                        ))}
                      </Stack>
                    </Box>
                  )}

                  {/* CLINICAL LABELING FINDINGS */}
                  {checkResult.findings && checkResult.findings.length > 0 && (
                    <Box sx={{ mb: 3 }}>
                      <Typography variant="subtitle2" fontWeight="700" color="text.primary" sx={{ mb: 1 }}>
                        Clinical Labeling Findings
                      </Typography>
                      <Stack spacing={1}>
                        {checkResult.findings.map((f, idx) => (
                          <Box
                            key={idx}
                            sx={{
                              p: 1.5,
                              borderRadius: 1.5,
                              border: "1px solid",
                              borderColor: "divider",
                              bgcolor: "background.paper",
                            }}
                          >
                            <Typography variant="body2" sx={{ lineHeight: 1.6 }}>
                              • {f}
                            </Typography>
                          </Box>
                        ))}
                      </Stack>
                    </Box>
                  )}

                  {/* PHARMACOLOGICAL MECHANISM */}
                  {checkResult.interaction && (
                    <Box sx={{ mb: 3 }}>
                      <Typography variant="subtitle2" fontWeight="700" color="text.primary" gutterBottom>
                        Pharmacological Mechanism
                      </Typography>
                      <Typography variant="body2" paragraph sx={{ lineHeight: 1.6, color: "text.secondary" }}>
                        {checkResult.interaction.interaction || checkResult.interaction.mechanism}
                      </Typography>
                      {checkResult.interaction.recommendation && (
                        <>
                          <Typography variant="subtitle2" fontWeight="700" color="text.primary" gutterBottom>
                            Recommended Clinical Precaution
                          </Typography>
                          <Typography variant="body2" paragraph sx={{ lineHeight: 1.6, color: "text.secondary" }}>
                            {checkResult.interaction.recommendation}
                          </Typography>
                        </>
                      )}
                    </Box>
                  )}

                  {/* AUTHORITATIVE ONLINE SOURCES */}
                  {checkResult.onlineSources && checkResult.onlineSources.length > 0 && (
                    <Box sx={{ mt: 3, pt: 2, borderTop: "1px solid", borderColor: "divider" }}>
                      <Typography variant="subtitle2" fontWeight="700" color="text.secondary" sx={{ mb: 1.5 }}>
                        Authoritative Sources Consulted
                      </Typography>
                      <Grid container spacing={2}>
                        {checkResult.onlineSources.map((src, idx) => (
                          <Grid item xs={12} sm={6} key={idx}>
                            <Card elevation={0} sx={{ height: "100%", p: 2 }}>
                              <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", mb: 1 }}>
                                <Chip size="small" label={src.section || src.source_type} color="primary" variant="outlined" />
                                {src.update_date && (
                                  <Typography variant="caption" color="text.secondary">
                                    {src.update_date}
                                  </Typography>
                                )}
                              </Box>
                              <Typography variant="subtitle2" fontWeight="700" sx={{ mb: 0.5 }}>
                                {src.source}
                              </Typography>
                              <Typography variant="caption" color="text.secondary" sx={{ display: "block", mb: 1.5, lineHeight: 1.4 }}>
                                {src.snippet}
                              </Typography>
                              <Button
                                size="small"
                                variant="text"
                                endIcon={<OpenInNewIcon sx={{ fontSize: 14 }} />}
                                href={src.url}
                                target="_blank"
                                rel="noopener noreferrer"
                                sx={{ p: 0, fontWeight: 700 }}
                              >
                                View Source Document
                              </Button>
                            </Card>
                          </Grid>
                        ))}
                      </Grid>
                    </Box>
                  )}

                  {/* EVIDENCE LIMITATIONS */}
                  {checkResult.limitations && (
                    <Box sx={{ mt: 3, p: 2, bgcolor: "background.subtle", borderRadius: 2 }}>
                      <Typography variant="caption" color="text.secondary" sx={{ display: "block", lineHeight: 1.5 }}>
                        <strong>Evidence Limitation:</strong> {checkResult.limitations}
                      </Typography>
                    </Box>
                  )}

                  {/* AI EXPLANATION ACTION */}
                  <Box sx={{ mt: 3, display: "flex", alignItems: "center", gap: 2 }}>
                    <Button
                      variant="contained"
                      color="secondary"
                      startIcon={aiLoading ? <CircularProgress size={18} color="inherit" /> : <SmartToyIcon />}
                      onClick={handleAIExplanation}
                      disabled={aiLoading}
                      sx={{ fontWeight: 700 }}
                    >
                      {aiLoading ? "Generating Explanation..." : "Explain Evidence with MedIntel AI"}
                    </Button>
                  </Box>

                  {aiError && <Alert severity="error" sx={{ mt: 2 }}>{aiError}</Alert>}
                </Card>

                {/* AI EXPLANATION OUTPUT */}
                {explanation && (
                  <Card elevation={0} sx={{ p: { xs: 2.5, sm: 3.5 }, border: "1px solid", borderColor: "secondary.main" }}>
                    <Box sx={{ display: "flex", alignItems: "center", gap: 1, mb: 2 }}>
                      <SmartToyIcon color="secondary" sx={{ fontSize: 24 }} />
                      <Typography variant="h6" fontWeight="700" color="secondary.main">
                        MedIntel AI Evidence-Grounded Explanation
                      </Typography>
                    </Box>

                    <Typography variant="body1" sx={{ whiteSpace: "pre-line", lineHeight: 1.8 }}>
                      {explanation}
                    </Typography>

                    <Divider sx={{ my: 2 }} />

                    <Box sx={{ display: "flex", alignItems: "center", gap: 1 }}>
                      <ShieldOutlinedIcon color="action" sx={{ fontSize: 18 }} />
                      <Typography variant="caption" color="text.secondary">
                        <strong>Medical Guidance Disclaimer:</strong> MedIntel AI generates explanations strictly grounded in retrieved FDA and NLM records. Not a substitute for professional medical advice, diagnosis, or clinical consultation.
                      </Typography>
                    </Box>
                  </Card>
                )}
              </Stack>
            );
          })()}
        </Box>
      )}
    </Box>
  );
}

export default InteractionChecker;