import { useState, useEffect } from "react";
import {
  Alert,
  Autocomplete,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Divider,
  Grid,
  Paper,
  Stack,
  TextField,
  Typography,
} from "@mui/material";

import SmartToyIcon from "@mui/icons-material/SmartToy";
import SendIcon from "@mui/icons-material/Send";
import WarningAmberIcon from "@mui/icons-material/WarningAmber";
import AutoAwesomeIcon from "@mui/icons-material/AutoAwesome";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import RefreshIcon from "@mui/icons-material/Refresh";
import OpenInNewIcon from "@mui/icons-material/OpenInNew";
import LanguageIcon from "@mui/icons-material/Language";

import { useNavigate, useLocation } from "react-router-dom";
import { chatAI } from "../../services/aiService";
import { getDrugNames } from "../../services/drugService";

const POPULAR_DRUGS = [
  "Warfarin",
  "Aspirin",
  "Ibuprofen",
  "Lisinopril",
  "Metformin",
  "Atorvastatin",
  "Omeprazole",
  "Amoxicillin",
  "Acetaminophen",
  "Naproxen",
  "Cyclosporine",
];

function AIAnalysis() {
  const navigate = useNavigate();
  const location = useLocation();

  const queryParams = new URLSearchParams(location.search);
  const initialDrug = queryParams.get("drug") || "";

  const [availableDrugNames, setAvailableDrugNames] = useState(POPULAR_DRUGS);
  const [selectedDrugName, setSelectedDrugName] = useState(initialDrug);
  const [question, setQuestion] = useState("");
  const [aiResponse, setAiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    loadDrugCatalog();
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
      console.warn("Failed to prefetch drug names, using default list:", e);
    }
  };

  const samplePrompts = [
    "What are the boxed warnings and precautions for this medicine?",
    "What are common drug-drug interactions for this medication?",
    "What is this medication used for and what are its side effects?",
    "Explain this medication in simple, patient-friendly language.",
  ];

  const handleAskAI = async (customPrompt) => {
    const promptText = customPrompt || question;
    if (!promptText.trim() && !selectedDrugName.trim()) {
      setError("Please select a medication or type a safety inquiry.");
      return;
    }

    const fullContextPrompt = selectedDrugName.trim()
      ? `Medication: ${selectedDrugName.trim()}. Question: ${promptText.trim() || 'Provide official FDA labeling details, boxed warnings, and precautions.'}`
      : promptText.trim();

    try {
      setLoading(true);
      setError("");
      setAiResponse(null);

      const response = await chatAI(fullContextPrompt);
      setAiResponse(response);
    } catch (err) {
      console.error("MedIntel AI request failed:", err);
      setError(
        err.response?.data?.message ||
          "MedIntel AI is temporarily unavailable. Please verify backend services."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1200, mx: "auto" }}>
      {/* MEDINTEL AI HERO HEADER */}
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: "flex", alignItems: "center", mb: 1 }}>
          <SmartToyIcon color="secondary" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              MedIntel AI Medication Intelligence
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Evidence-grounded medical information retrieved live from U.S. FDA Drug Labeling, DailyMed, and MedlinePlus.
            </Typography>
          </Box>
        </Box>
      </Box>

      {/* CONTEXTUAL MEDICATION SELECTOR & QUESTION INPUT */}
      <Paper elevation={0} sx={{ p: { xs: 2.5, md: 4 }, borderRadius: 3, mb: 4, border: "1px solid", borderColor: "divider" }}>
        <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", flexWrap: "wrap", mb: 2 }}>
          <Typography variant="h6" fontWeight="700" sx={{ display: "flex", alignItems: "center" }}>
            <AutoAwesomeIcon color="secondary" sx={{ mr: 1 }} />
            Medication Query & Online Evidence Scope
          </Typography>
          <Chip
            icon={<LanguageIcon sx={{ fontSize: 16 }} />}
            label="Internet-Connected & Grounded"
            size="small"
            color="primary"
            variant="outlined"
            sx={{ fontWeight: 600 }}
          />
        </Box>

        <Grid container spacing={2} sx={{ mb: 3 }}>
          <Grid item xs={12} md={5}>
            <Typography variant="caption" fontWeight="700" color="text.secondary" display="block" sx={{ mb: 0.5 }}>
              OPTIONAL: MEDICATION OF INTEREST
            </Typography>
            <Autocomplete
              freeSolo
              options={availableDrugNames}
              value={selectedDrugName}
              onInputChange={(_event, newInputValue) => setSelectedDrugName(newInputValue)}
              onChange={(_event, newValue) => setSelectedDrugName(newValue || "")}
              renderInput={(params) => (
                <TextField
                  {...params}
                  fullWidth
                  placeholder="e.g. Warfarin, Metformin, Lisinopril..."
                />
              )}
            />
          </Grid>

          <Grid item xs={12} md={7}>
            <Typography variant="caption" fontWeight="700" color="text.secondary" display="block" sx={{ mb: 0.5 }}>
              YOUR CLINICAL OR SAFETY QUESTION
            </Typography>
            <TextField
              fullWidth
              placeholder="e.g. What are the boxed warnings and drug interactions for this medicine?"
              value={question}
              onChange={(e) => {
                setQuestion(e.target.value);
                setError("");
              }}
            />
          </Grid>
        </Grid>

        {/* QUICK CONTEXT PROMPT CHIPS */}
        <Typography variant="caption" fontWeight="700" color="text.secondary" display="block" sx={{ mb: 1 }}>
          QUICK PROMPTS:
        </Typography>
        <Box sx={{ display: "flex", gap: 1, flexWrap: "wrap", mb: 3 }}>
          {samplePrompts.map((p, idx) => (
            <Chip
              key={idx}
              label={p}
              onClick={() => {
                setQuestion(p);
                handleAskAI(p);
              }}
              color="secondary"
              variant="outlined"
              clickable
              size="small"
              sx={{ borderRadius: 2 }}
            />
          ))}
        </Box>

        <Button
          variant="contained"
          color="secondary"
          size="large"
          endIcon={<SendIcon />}
          onClick={() => handleAskAI()}
          disabled={loading}
          sx={{ px: 4, py: 1.2, borderRadius: 2, fontWeight: 700 }}
        >
          {loading ? <CircularProgress size={24} color="inherit" /> : "Retrieve Online Evidence & Consult AI"}
        </Button>

        {error && <Alert severity="error" sx={{ mt: 3 }}>{error}</Alert>}
      </Paper>

      {/* LOADING STATE */}
      {loading && (
        <Paper elevation={0} sx={{ p: 4, textAlign: "center", borderRadius: 3, mb: 4, border: "1px solid", borderColor: "divider" }}>
          <CircularProgress size={40} color="secondary" sx={{ mb: 2 }} />
          <Typography variant="h6" fontWeight="700">
            Querying U.S. FDA Drug Labeling, DailyMed, and MedlinePlus...
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
            Retrieving official evidence blocks and generating grounded explanation.
          </Typography>
        </Paper>
      )}

      {/* STRUCTURED AI RESPONSE DISPLAY */}
      {aiResponse && (
        <Paper
          elevation={0}
          sx={{
            p: { xs: 3, md: 4 },
            borderRadius: 3,
            bgcolor: "background.paper",
            border: "1px solid",
            borderColor: "secondary.main",
            boxShadow: (theme) =>
              theme.palette.mode === "dark"
                ? "0 8px 24px rgba(0, 0, 0, 0.4)"
                : "0 8px 24px rgba(124, 58, 237, 0.12)",
            mb: 4,
          }}
        >
          <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: 2, mb: 2 }}>
            <Box sx={{ display: "flex", alignItems: "center" }}>
              <SmartToyIcon color="secondary" sx={{ mr: 1.5, fontSize: 32 }} />
              <Typography variant="h5" fontWeight="800" color="secondary">
                Grounded Medication Intelligence
              </Typography>
            </Box>
            <Stack direction="row" spacing={1}>
              {aiResponse.status && (
                <Chip
                  size="small"
                  label={`Evidence Status: ${aiResponse.status.replace(/_/g, " ")}`}
                  color="secondary"
                  sx={{ fontWeight: 700 }}
                />
              )}
              {selectedDrugName && (
                <Chip label={selectedDrugName} color="primary" variant="outlined" sx={{ fontWeight: 700 }} />
              )}
            </Stack>
          </Box>

          <Divider sx={{ mb: 3 }} />

          {/* WARNINGS & BOXED WARNINGS */}
          {aiResponse.warnings && aiResponse.warnings.length > 0 && (
            <Box sx={{ mb: 3 }}>
              <Typography variant="subtitle2" fontWeight="800" color="error.main" sx={{ mb: 1, display: "flex", alignItems: "center" }}>
                <WarningAmberIcon sx={{ mr: 1, fontSize: 20 }} /> Official FDA Warnings & Contraindications:
              </Typography>
              <Stack spacing={1}>
                {aiResponse.warnings.map((w, idx) => (
                  <Alert severity="error" key={idx} sx={{ borderRadius: 2.5 }}>
                    {w}
                  </Alert>
                ))}
              </Stack>
            </Box>
          )}

          {/* READABLE GROUNDED ANSWER */}
          <Typography variant="body1" sx={{ whiteSpace: "pre-line", lineHeight: 1.8, fontSize: "1.05rem", mb: 3 }}>
            {aiResponse.message || aiResponse.answer}
          </Typography>

          {/* FINDINGS BULLETS */}
          {aiResponse.findings && aiResponse.findings.length > 0 && (
            <Box sx={{ mb: 3 }}>
              <Typography variant="subtitle2" fontWeight="800" color="primary" sx={{ mb: 1 }}>
                Key Clinical Findings:
              </Typography>
              <Stack spacing={1}>
                {aiResponse.findings.map((f, idx) => (
                  <Paper key={idx} variant="outlined" sx={{ p: 1.5, borderRadius: 2, bgcolor: "background.default" }}>
                    <Typography variant="body2" sx={{ lineHeight: 1.5 }}>
                      &bull; {f}
                    </Typography>
                  </Paper>
                ))}
              </Stack>
            </Box>
          )}

          {/* CLICKABLE SOURCES CITATIONS */}
          {aiResponse.sources && aiResponse.sources.length > 0 && (
            <Box sx={{ mb: 3, pt: 2, borderTop: "1px solid", borderColor: "divider" }}>
              <Typography variant="subtitle2" fontWeight="800" color="text.secondary" sx={{ mb: 1.5 }}>
                Authoritative Sources Consulted:
              </Typography>
              <Grid container spacing={2}>
                {aiResponse.sources.map((src, idx) => (
                  <Grid item xs={12} sm={6} key={idx}>
                    <Card variant="outlined" sx={{ borderRadius: 3, height: "100%", bgcolor: "background.default" }}>
                      <CardContent sx={{ p: 2 }}>
                        <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 1 }}>
                          <Chip size="small" label={src.section || src.source_type} color="secondary" variant="outlined" />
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
                        {src.url && (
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
                        )}
                      </CardContent>
                    </Card>
                  </Grid>
                ))}
              </Grid>
            </Box>
          )}

          {/* EVIDENCE LIMITATIONS */}
          {aiResponse.limitations && (
            <Box sx={{ mb: 3, p: 2, bgcolor: "background.subtle", borderRadius: 2.5 }}>
              <Typography variant="caption" color="text.secondary" sx={{ display: "block", lineHeight: 1.5 }}>
                <strong>Evidence Limitation:</strong> {aiResponse.limitations}
              </Typography>
            </Box>
          )}

          <Divider sx={{ my: 3 }} />

          {/* CONTEXTUAL FOLLOW-UP ACTION BUTTONS */}
          <Typography variant="caption" fontWeight="700" color="text.secondary" display="block" sx={{ mb: 1.5 }}>
            CONTEXTUAL FOLLOW-UP ACTIONS:
          </Typography>
          <Box sx={{ display: "flex", gap: 1.5, flexWrap: "wrap", mb: 3 }}>
            {selectedDrugName && (
              <Button
                variant="outlined"
                color="warning"
                size="small"
                startIcon={<CompareArrowsIcon />}
                onClick={() => navigate(`/interactions?drug1=${encodeURIComponent(selectedDrugName)}`)}
              >
                Evaluate Drug Interactions
              </Button>
            )}
            <Button
              variant="outlined"
              size="small"
              startIcon={<RefreshIcon />}
              onClick={() => {
                setAiResponse(null);
                setQuestion("");
              }}
            >
              Ask Another Inquiry
            </Button>
          </Box>

          {/* PERMANENT SAFETY BANNER */}
          <Box sx={{ p: 2, bgcolor: "warning.subtle", borderRadius: 2.5, display: "flex", alignItems: "center" }}>
            <WarningAmberIcon color="warning" sx={{ mr: 1.5, fontSize: 26 }} />
            <Typography variant="caption" color="text.secondary" sx={{ lineHeight: 1.4 }}>
              <strong>Medical Guidance Disclaimer:</strong> {aiResponse.disclaimer || "This information is educational and grounded in official published labeling. It does not replace advice from a qualified healthcare professional."}
            </Typography>
          </Box>
        </Paper>
      )}
    </Box>
  );
}

export default AIAnalysis;