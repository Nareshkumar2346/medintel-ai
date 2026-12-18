import { useState, useEffect, useRef } from "react";
import {
  Alert,
  Avatar,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Container,
  Divider,
  Grid,
  IconButton,
  Paper,
  Stack,
  TextField,
  Typography,
} from "@mui/material";

import SmartToyIcon from "@mui/icons-material/SmartToy";
import PersonIcon from "@mui/icons-material/Person";
import SendIcon from "@mui/icons-material/Send";
import DeleteSweepIcon from "@mui/icons-material/DeleteSweep";
import VerifiedUserIcon from "@mui/icons-material/VerifiedUser";
import WarningAmberIcon from "@mui/icons-material/WarningAmber";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";
import OpenInNewIcon from "@mui/icons-material/OpenInNew";
import ReplayIcon from "@mui/icons-material/Replay";
import LanguageIcon from "@mui/icons-material/Language";

import { chatAI, getAIStatus } from "../../services/aiService";

function AIChat() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: "assistant",
      text: "Hello! I am MedIntel AI, your internet-connected, evidence-grounded medication information assistant. Ask about any medication, interaction risk, or clinical warning. I retrieve and cite official labeling from the U.S. FDA (openFDA), DailyMed SPL, and MedlinePlus in real time.",
      status: "EVIDENCE_FOUND",
      sources: [
        {
          source: "U.S. FDA Drug Labeling (openFDA)",
          source_type: "OFFICIAL_LABEL",
          url: "https://labels.fda.gov",
          section: "Drug Labeling & Interactions",
          update_date: "Live Online Source",
          snippet: "Official FDA-approved prescribing information and structured labeling.",
        },
        {
          source: "National Library of Medicine (MedlinePlus)",
          source_type: "PATIENT_EDUCATION",
          url: "https://medlineplus.gov",
          section: "Patient Medication Information",
          update_date: "Live Online Source",
          snippet: "Authoritative health summaries, uses, and precautions from the NIH/NLM.",
        },
      ],
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    },
  ]);
  const [inputMessage, setInputMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [aiStatus, setAiStatus] = useState(null);
  const [conversationId, setConversationId] = useState(`session_${Date.now()}`);

  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  useEffect(() => {
    loadAIStatus();
  }, []);

  const loadAIStatus = async () => {
    try {
      const statusData = await getAIStatus();
      setAiStatus(statusData);
    } catch (e) {
      console.error("Failed to fetch MedIntel AI status:", e);
    }
  };

  const suggestedQuestions = [
    "What are the boxed warnings for Warfarin?",
    "Can I take Aspirin and Warfarin together?",
    "Does Ibuprofen interact with Lisinopril?",
    "What precautions are noted for Metformin?",
  ];

  const handleSendMessage = async (customText) => {
    const textToSend = customText || inputMessage;
    if (!textToSend.trim() || loading) return;

    const userMsg = {
      id: Date.now(),
      sender: "user",
      text: textToSend.trim(),
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };

    setMessages((prev) => [...prev, userMsg]);
    if (!customText) setInputMessage("");
    setLoading(true);
    setError("");

    try {
      const response = await chatAI(textToSend.trim(), conversationId);
      const assistantMsg = {
        id: Date.now() + 1,
        sender: "assistant",
        text: response.message || response.answer || "No response received.",
        status: response.status || "EVIDENCE_FOUND",
        identifiedDrugs: response.identified_drugs || [],
        findings: response.findings || [],
        warnings: response.warnings || [],
        limitations: response.limitations || "",
        sources: response.sources || [],
        sourcesConsulted: response.sources_consulted || [],
        retrievedAt: response.retrieved_at,
        disclaimer: response.disclaimer,
        provider: response.provider,
        model: response.model,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      };
      setMessages((prev) => [...prev, assistantMsg]);
    } catch (err) {
      console.error("Chat error:", err);
      setError("Unable to connect to MedIntel AI assistant. Please check backend services.");
    } finally {
      setLoading(false);
    }
  };

  const handleClearChat = () => {
    setMessages([
      {
        id: Date.now(),
        sender: "assistant",
        text: "Conversation cleared. What medication or interaction inquiry can I assist you with?",
        sources: [],
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      },
    ]);
    setConversationId(`session_${Date.now()}`);
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const getStatusChipColor = (status) => {
    switch (status) {
      case "EVIDENCE_FOUND":
        return "success";
      case "NO_RELEVANT_EVIDENCE_FOUND":
        return "info";
      case "DRUG_IDENTITY_AMBIGUOUS":
      case "CONFLICTING_EVIDENCE":
        return "warning";
      case "DRUG_NOT_RECOGNIZED":
      case "SOURCE_UNAVAILABLE":
        return "error";
      default:
        return "secondary";
    }
  };

  return (
    <Container maxWidth="lg" sx={{ py: 3 }}>
      {/* HEADER BAR */}
      <Paper
        elevation={0}
        sx={{
          p: { xs: 2.5, sm: 3 },
          mb: 3,
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          background: (theme) =>
            theme.palette.mode === "dark"
              ? "linear-gradient(135deg, rgba(167,139,250,0.12) 0%, rgba(56,189,248,0.06) 100%)"
              : "linear-gradient(135deg, rgba(124,58,237,0.06) 0%, rgba(2,132,199,0.04) 100%)",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          flexWrap: "wrap",
          gap: 2,
        }}
      >
        <Box sx={{ display: "flex", alignItems: "center", gap: 2 }}>
          <Avatar sx={{ bgcolor: "secondary.main", width: 48, height: 48 }}>
            <SmartToyIcon sx={{ fontSize: 28 }} />
          </Avatar>
          <Box>
            <Typography variant="h5" fontWeight="700" color="primary">
              MedIntel AI Assistant
            </Typography>

            <Stack direction="row" spacing={1} alignItems="center" flexWrap="wrap" sx={{ mt: 0.5, gap: 0.5 }}>
              <Chip
                icon={<LanguageIcon sx={{ fontSize: 16 }} />}
                label="Internet-Connected (FDA openFDA • DailyMed • MedlinePlus)"
                size="small"
                color="primary"
                variant="outlined"
                sx={{ fontWeight: 600, fontSize: "0.75rem" }}
              />
              <Chip
                icon={<VerifiedUserIcon sx={{ fontSize: 16 }} />}
                label="PostgreSQL Verified Baseline"
                size="small"
                color="success"
                variant="outlined"
                sx={{ fontWeight: 600, fontSize: "0.75rem" }}
              />
            </Stack>
          </Box>
        </Box>

        <Button
          variant="outlined"
          color="secondary"
          size="small"
          startIcon={<DeleteSweepIcon />}
          onClick={handleClearChat}
          sx={{ borderRadius: 2 }}
        >
          Clear Chat
        </Button>
      </Paper>

      {/* SUGGESTED PROMPTS */}
      <Box sx={{ mb: 2 }}>
        <Typography variant="caption" fontWeight="700" color="text.secondary" sx={{ textTransform: "uppercase", display: "block", mb: 1 }}>
          Suggested Inquiries:
        </Typography>
        <Stack direction="row" spacing={1} flexWrap="wrap" useFlexGap sx={{ gap: 1 }}>
          {suggestedQuestions.map((q, idx) => (
            <Chip
              key={idx}
              label={q}
              onClick={() => handleSendMessage(q)}
              disabled={loading}
              sx={{ cursor: "pointer", "&:hover": { bgcolor: "action.hover" } }}
            />
          ))}
        </Stack>
      </Box>

      {/* CHAT MESSAGES CONTAINER */}
      <Paper
        elevation={0}
        sx={{
          p: { xs: 2, sm: 3 },
          mb: 3,
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          height: 520,
          overflowY: "auto",
          display: "flex",
          flexDirection: "column",
          gap: 2.5,
          bgcolor: "background.paper",
        }}
      >
        {messages.map((msg) => (
          <Box
            key={msg.id}
            sx={{
              display: "flex",
              flexDirection: msg.sender === "user" ? "row-reverse" : "row",
              alignItems: "flex-start",
              gap: 1.5,
            }}
          >
            <Avatar
              sx={{
                bgcolor: msg.sender === "user" ? "primary.main" : "secondary.main",
                width: 38,
                height: 38,
              }}
            >
              {msg.sender === "user" ? <PersonIcon /> : <SmartToyIcon />}
            </Avatar>

            <Box
              sx={{
                maxWidth: "85%",
                p: { xs: 2, sm: 2.5 },
                borderRadius: 2.5,
                bgcolor: msg.sender === "user" ? "primary.main" : "background.default",
                color: msg.sender === "user" ? "primary.contrastText" : "text.primary",
                boxShadow: (theme) =>
                  msg.sender === "user"
                    ? theme.palette.mode === "dark"
                      ? "0 4px 14px rgba(0,0,0,0.4)"
                      : "0 4px 14px rgba(2, 132, 199, 0.2)"
                    : "none",
                border: msg.sender === "assistant" ? "1px solid" : "none",
                borderColor: "divider",
              }}
            >
              {/* ASSISTANT STATUS BADGE & IDENTIFIED DRUGS */}
              {msg.sender === "assistant" && (
                <Box sx={{ display: "flex", alignItems: "center", gap: 1, flexWrap: "wrap", mb: 1.5 }}>
                  {msg.status && (
                    <Chip
                      size="small"
                      label={`Evidence Status: ${msg.status.replace(/_/g, " ")}`}
                      color={getStatusChipColor(msg.status)}
                      sx={{ fontWeight: 800, fontSize: "0.7rem", height: 22 }}
                    />
                  )}
                  {msg.identifiedDrugs?.map((d, dIdx) => (
                    <Chip
                      key={dIdx}
                      size="small"
                      label={d}
                      variant="outlined"
                      sx={{ fontSize: "0.7rem", height: 22 }}
                    />
                  ))}
                </Box>
              )}

              {/* READABLE ANSWER */}
              <Typography variant="body1" sx={{ whiteSpace: "pre-line", lineHeight: 1.6, fontSize: "0.95rem" }}>
                {msg.text}
              </Typography>

              {/* WARNINGS / CONTRAINDICATIONS */}
              {msg.warnings && msg.warnings.length > 0 && (
                <Box sx={{ mt: 2 }}>
                  <Typography variant="caption" fontWeight="800" color="error.main" sx={{ display: "flex", alignItems: "center", mb: 0.5 }}>
                    <WarningAmberIcon sx={{ fontSize: 16, mr: 0.5 }} /> Official FDA Warnings & Contraindications:
                  </Typography>
                  <Stack spacing={0.5}>
                    {msg.warnings.map((w, wIdx) => (
                      <Alert severity="error" key={wIdx} sx={{ py: 0.5, px: 1.5, fontSize: "0.85rem", borderRadius: 2 }}>
                        {w}
                      </Alert>
                    ))}
                  </Stack>
                </Box>
              )}

              {/* KEY FINDINGS */}
              {msg.findings && msg.findings.length > 0 && (
                <Box sx={{ mt: 1.5 }}>
                  <Typography variant="caption" fontWeight="800" color="primary" sx={{ display: "block", mb: 0.5 }}>
                    Key Clinical Findings:
                  </Typography>
                  <Stack spacing={0.5}>
                    {msg.findings.map((f, fIdx) => (
                      <Paper key={fIdx} variant="outlined" sx={{ p: 1, borderRadius: 2, bgcolor: "background.paper" }}>
                        <Typography variant="caption" color="text.primary" sx={{ lineHeight: 1.4, display: "block" }}>
                          &bull; {f}
                        </Typography>
                      </Paper>
                    ))}
                  </Stack>
                </Box>
              )}

              {/* CLICKABLE SOURCES CITATIONS */}
              {msg.sources && msg.sources.length > 0 && (
                <Box sx={{ mt: 2, pt: 1.5, borderTop: "1px solid", borderColor: "divider" }}>
                  <Typography variant="caption" fontWeight="800" color="text.secondary" display="block" sx={{ mb: 1 }}>
                    CITATIONS & VERIFIED SOURCES:
                  </Typography>
                  <Grid container spacing={1}>
                    {msg.sources.map((s, sIdx) => (
                      <Grid item xs={12} sm={6} key={sIdx}>
                        <Card variant="outlined" sx={{ p: 1, borderRadius: 2, bgcolor: "background.paper" }}>
                          <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 0.5 }}>
                            <Chip
                              size="small"
                              label={s.section || s.source_type || "Source"}
                              color="secondary"
                              variant="outlined"
                              sx={{ height: 18, fontSize: "0.65rem" }}
                            />
                            {s.update_date && (
                              <Typography variant="caption" color="text.secondary" sx={{ fontSize: "0.65rem" }}>
                                {s.update_date}
                              </Typography>
                            )}
                          </Box>
                          <Typography variant="caption" fontWeight="700" sx={{ display: "block" }}>
                            {s.source}
                          </Typography>
                          {s.snippet && (
                            <Typography variant="caption" color="text.secondary" sx={{ display: "block", mb: 0.5, fontSize: "0.7rem", lineHeight: 1.3 }}>
                              {s.snippet}
                            </Typography>
                          )}
                          {s.url && (
                            <Button
                              size="small"
                              variant="text"
                              href={s.url}
                              target="_blank"
                              rel="noopener noreferrer"
                              endIcon={<OpenInNewIcon sx={{ fontSize: 12 }} />}
                              sx={{ p: 0, fontSize: "0.7rem", fontWeight: 700 }}
                            >
                              View Official Document
                            </Button>
                          )}
                        </Card>
                      </Grid>
                    ))}
                  </Grid>
                </Box>
              )}

              {/* LIMITATIONS */}
              {msg.limitations && (
                <Box sx={{ mt: 1.5, p: 1, bgcolor: "action.hover", borderRadius: 1.5 }}>
                  <Typography variant="caption" color="text.secondary" sx={{ fontSize: "0.7rem", display: "block" }}>
                    <strong>Limitation:</strong> {msg.limitations}
                  </Typography>
                </Box>
              )}

              <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mt: 1 }}>
                <Typography variant="caption" sx={{ opacity: 0.7, fontSize: "0.7rem" }}>
                  {msg.timestamp} {msg.retrievedAt ? `(Retrieved: ${new Date(msg.retrievedAt).toLocaleTimeString()})` : ""}
                </Typography>
                {msg.status === "SOURCE_UNAVAILABLE" && (
                  <Button
                    size="small"
                    startIcon={<ReplayIcon sx={{ fontSize: 14 }} />}
                    onClick={() => handleSendMessage(inputMessage || msg.text)}
                    sx={{ fontSize: "0.7rem", py: 0 }}
                  >
                    Retry
                  </Button>
                )}
              </Box>
            </Box>
          </Box>
        ))}

        {loading && (
          <Box sx={{ display: "flex", alignItems: "center", gap: 1.5, pl: 1 }}>
            <Avatar sx={{ bgcolor: "secondary.main", width: 38, height: 38 }}>
              <SmartToyIcon />
            </Avatar>
            <Paper sx={{ p: 2, borderRadius: 3, bgcolor: "background.default", border: "1px solid", borderColor: "divider", display: "flex", alignItems: "center", gap: 1.5 }}>
              <CircularProgress size={20} color="secondary" />
              <Typography variant="body2" color="text.secondary">
                Retrieving live evidence from FDA openFDA, DailyMed, and MedlinePlus...
              </Typography>
            </Paper>
          </Box>
        )}

        <div ref={messagesEndRef} />
      </Paper>

      {error && (
        <Alert
          severity="error"
          sx={{ mb: 2 }}
          action={
            <Button color="inherit" size="small" startIcon={<ReplayIcon />} onClick={() => handleSendMessage()}>
              Retry
            </Button>
          }
        >
          {error}
        </Alert>
      )}

      {/* INPUT AREA */}
      <Paper
        elevation={0}
        sx={{
          p: 1.5,
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          display: "flex",
          alignItems: "center",
          gap: 1.5,
          bgcolor: "background.paper",
        }}
      >
        <TextField
          fullWidth
          multiline
          maxRows={3}
          placeholder="Ask a medication question or enter drug names (e.g., Can I take Aspirin and Warfarin?)..."
          value={inputMessage}
          onChange={(e) => setInputMessage(e.target.value)}
          onKeyDown={handleKeyDown}
          disabled={loading}
          variant="standard"
          InputProps={{ disableUnderline: true, sx: { px: 1.5, fontSize: "0.95rem" } }}
        />

        <Button
          variant="contained"
          color="secondary"
          endIcon={<SendIcon />}
          onClick={() => handleSendMessage()}
          disabled={loading || !inputMessage.trim()}
          sx={{ px: 3, py: 1.2, borderRadius: 2, fontWeight: 700 }}
        >
          Send
        </Button>
      </Paper>
    </Container>
  );
}

export default AIChat;
