import { useState } from "react";
import {
  AppBar,
  Avatar,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  Container,
  Divider,
  Drawer,
  Grid,
  IconButton,
  List,
  ListItem,
  ListItemText,
  Paper,
  Stack,
  Toolbar,
  Tooltip,
  Typography,
} from "@mui/material";

import LocalHospitalIcon from "@mui/icons-material/LocalHospital";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import MedicationIcon from "@mui/icons-material/Medication";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import FolderSpecialIcon from "@mui/icons-material/FolderSpecial";
import HealthAndSafetyIcon from "@mui/icons-material/HealthAndSafety";
import HistoryIcon from "@mui/icons-material/History";
import SecurityIcon from "@mui/icons-material/Security";
import CheckCircleIcon from "@mui/icons-material/CheckCircle";
import MenuIcon from "@mui/icons-material/Menu";
import CloseIcon from "@mui/icons-material/Close";
import ArrowForwardIcon from "@mui/icons-material/ArrowForward";
import ShieldIcon from "@mui/icons-material/Shield";
import AnalyticsIcon from "@mui/icons-material/Analytics";
import VerifiedUserIcon from "@mui/icons-material/VerifiedUser";
import MemoryIcon from "@mui/icons-material/Memory";
import StorageIcon from "@mui/icons-material/Storage";
import ComputerIcon from "@mui/icons-material/Computer";
import LockIcon from "@mui/icons-material/Lock";
import DvrIcon from "@mui/icons-material/Dvr";
import DarkModeIcon from "@mui/icons-material/DarkMode";
import LightModeIcon from "@mui/icons-material/LightMode";

import { useNavigate } from "react-router-dom";
import { useColorMode } from "../../context/ColorModeContext";

function Home() {
  const navigate = useNavigate();
  const { mode, toggleColorMode } = useColorMode();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const isDark = mode === "dark";

  const scrollToSection = (id) => {
    setMobileMenuOpen(false);
    const element = document.getElementById(id);
    if (element) {
      element.scrollIntoView({ behavior: "smooth" });
    }
  };

  const navLinks = [
    { label: "Features", id: "features" },
    { label: "AI Assistant", id: "ai-assistant" },
    { label: "Privacy & Architecture", id: "privacy" },
    { label: "Clinical Safety", id: "safety" },
    { label: "How It Works", id: "how-it-works" },
    { label: "Technology", id: "technology" },
  ];

  const valueStripItems = [
    "Verified Medication Catalog",
    "Live Drug-Drug Interaction Analysis",
    "Evidence-Grounded AI Explanations",
    "Privacy-First Architecture",
  ];

  const features = [
    {
      title: "Medication Search",
      description: "Search active ingredients, structured indications, dosages, and labeling from verified registries.",
      icon: <MedicationIcon color="primary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "Interaction Checker",
      description: "Evaluate multi-drug combinations against FDA structured labeling and verified interaction callsets.",
      icon: <CompareArrowsIcon color="secondary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "MedIntel AI Assistant",
      description: "Ask natural language questions and receive plain-language summaries strictly grounded in official labeling.",
      icon: <SmartToyIcon color="primary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "My Medications",
      description: "Maintain and track your personal prescription list, dosages, schedules, and clinical notes in one place.",
      icon: <FolderSpecialIcon color="secondary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "Safety Center",
      description: "Review comprehensive medication administration guidelines, warning signs, and patient safety rules.",
      icon: <HealthAndSafetyIcon color="primary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "Medication History",
      description: "Review your recent searches, interaction checks, and generated AI safety explanations securely.",
      icon: <HistoryIcon color="secondary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "AI Analysis",
      description: "Use contextual AI tools to analyze complex pharmaceutical labeling, warnings, and precautions.",
      icon: <AnalyticsIcon color="primary" sx={{ fontSize: 32 }} />,
    },
    {
      title: "Secure Profile",
      description: "Manage your account, credentials, and privacy settings through authenticated role-based controls.",
      icon: <SecurityIcon color="secondary" sx={{ fontSize: 32 }} />,
    },
  ];

  const safetyPrinciples = [
    {
      title: "1. Verified Data",
      description: "Medication and interaction facts originate strictly from official government registries and validated clinical databases.",
      icon: <VerifiedUserIcon color="primary" sx={{ fontSize: 28 }} />,
    },
    {
      title: "2. Evidence-Grounded Context",
      description: "AI explanations are strictly constrained to retrieved evidence items, eliminating unsupported clinical hallucinations.",
      icon: <ShieldIcon color="secondary" sx={{ fontSize: 28 }} />,
    },
    {
      title: "3. Explicit Clinical Uncertainty",
      description: "When verified information is unavailable, MedIntel explicitly states so rather than guessing or fabricating safety.",
      icon: <CheckCircleIcon color="primary" sx={{ fontSize: 28 }} />,
    },
    {
      title: "4. Professional Guidance",
      description: "MedIntel serves as an educational assistant and never replaces the clinical evaluation of a licensed physician or pharmacist.",
      icon: <HealthAndSafetyIcon color="secondary" sx={{ fontSize: 28 }} />,
    },
  ];

  const workflowSteps = [
    { step: "01", name: "Query Ingestion", desc: "User searches for a drug or enters multiple medication names." },
    { step: "02", name: "Registry Verification", desc: "MedIntel checks RxNorm, openFDA, DailyMed, and the PostgreSQL baseline." },
    { step: "03", name: "Evidence Synthesis", desc: "Structured boxed warnings, contraindications, and interaction sections are isolated." },
    { step: "04", name: "Grounded Delivery", desc: "Patient-friendly educational summary is rendered with official source citations." },
  ];

  const techStack = [
    { name: "Frontend", desc: "React 19 + Vite + Material UI", icon: <ComputerIcon color="primary" /> },
    { name: "Backend Gateway", desc: "Spring Boot + Spring Security + JWT", icon: <SecurityIcon color="secondary" /> },
    { name: "Database", desc: "PostgreSQL 17 (medintel_db)", icon: <StorageIcon color="primary" /> },
    { name: "AI Microservice", desc: "Python 3.12 + FastAPI", icon: <AnalyticsIcon color="secondary" /> },
    { name: "Local Inference Engine", desc: "llama-cpp-python + Qwen2.5-3B", icon: <MemoryIcon color="primary" /> },
  ];

  return (
    <Box sx={{ bgcolor: "background.default", color: "text.primary", minHeight: "100vh" }}>
      {/* 1. PUBLIC NAVIGATION */}
      <AppBar
        position="sticky"
        elevation={0}
        sx={{
          bgcolor: isDark ? "rgba(11, 19, 41, 0.9)" : "rgba(255, 255, 255, 0.9)",
          backdropFilter: "blur(12px)",
          borderBottom: "1px solid",
          borderColor: "divider",
          color: "text.primary",
        }}
      >
        <Container maxWidth="xl">
          <Toolbar disableGutters sx={{ justifyContent: "space-between", height: 70 }}>
            {/* BRAND LOGO */}
            <Box sx={{ display: "flex", alignItems: "center", cursor: "pointer" }} onClick={() => navigate("/")}>
              <Box
                sx={{
                  display: "flex",
                  p: 1,
                  borderRadius: 2,
                  bgcolor: isDark ? "rgba(56, 189, 248, 0.12)" : "rgba(2, 132, 199, 0.08)",
                  color: "primary.main",
                  mr: 1.5,
                }}
              >
                <LocalHospitalIcon sx={{ fontSize: 26 }} />
              </Box>
              <Box>
                <Typography variant="h6" fontWeight="800" color="primary" sx={{ lineHeight: 1.1, letterSpacing: "-0.02em" }}>
                  MEDINTEL<span style={{ color: isDark ? "#a78bfa" : "#7c3aed" }}>.AI</span>
                </Typography>
                <Typography variant="caption" color="text.secondary" fontWeight="600" display="block">
                  Medication Intelligence
                </Typography>
              </Box>
            </Box>

            {/* DESKTOP NAV LINKS */}
            <Stack direction="row" spacing={3.5} sx={{ display: { xs: "none", md: "flex" }, alignItems: "center" }}>
              {navLinks.map((link) => (
                <Typography
                  key={link.id}
                  variant="body2"
                  fontWeight="600"
                  color="text.secondary"
                  sx={{
                    cursor: "pointer",
                    transition: "color 0.15s ease",
                    "&:hover": { color: "primary.main" },
                  }}
                  onClick={() => scrollToSection(link.id)}
                >
                  {link.label}
                </Typography>
              ))}
            </Stack>

            {/* DESKTOP CTA BUTTONS + THEME TOGGLE */}
            <Stack direction="row" spacing={1.5} alignItems="center" sx={{ display: { xs: "none", md: "flex" } }}>
              <Tooltip title={`Switch to ${isDark ? "Light" : "Dark"} Mode`}>
                <IconButton onClick={toggleColorMode} color="inherit" aria-label="Toggle theme" size="small">
                  {isDark ? <LightModeIcon color="warning" sx={{ fontSize: 20 }} /> : <DarkModeIcon sx={{ fontSize: 20 }} />}
                </IconButton>
              </Tooltip>

              <Button
                variant="outlined"
                color="primary"
                onClick={() => navigate("/login")}
                sx={{ px: 2.5 }}
              >
                Sign In
              </Button>
              <Button
                variant="contained"
                color="primary"
                onClick={() => navigate("/register")}
                sx={{ px: 2.5 }}
              >
                Get Started
              </Button>
            </Stack>

            {/* MOBILE HAMBURGER BUTTON */}
            <Stack direction="row" spacing={1} alignItems="center" sx={{ display: { xs: "flex", md: "none" } }}>
              <Tooltip title={`Switch to ${isDark ? "Light" : "Dark"} Mode`}>
                <IconButton onClick={toggleColorMode} color="inherit" aria-label="Toggle theme" size="small">
                  {isDark ? <LightModeIcon color="warning" sx={{ fontSize: 20 }} /> : <DarkModeIcon sx={{ fontSize: 20 }} />}
                </IconButton>
              </Tooltip>
              <IconButton color="primary" onClick={() => setMobileMenuOpen(true)} aria-label="Open menu">
                <MenuIcon />
              </IconButton>
            </Stack>
          </Toolbar>
        </Container>
      </AppBar>

      {/* MOBILE DRAWER */}
      <Drawer
        anchor="right"
        open={mobileMenuOpen}
        onClose={() => setMobileMenuOpen(false)}
        PaperProps={{ sx: { bgcolor: "background.paper", width: 280, p: 3 } }}
      >
        <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 3 }}>
          <Typography variant="h6" fontWeight="800" color="primary">
            MEDINTEL.AI
          </Typography>
          <IconButton onClick={() => setMobileMenuOpen(false)} aria-label="Close menu">
            <CloseIcon />
          </IconButton>
        </Box>
        <Divider sx={{ mb: 2 }} />
        <List disablePadding>
          {navLinks.map((link) => (
            <ListItem
              key={link.id}
              button
              onClick={() => scrollToSection(link.id)}
              sx={{ borderRadius: 1.5, mb: 0.5 }}
            >
              <ListItemText primary={link.label} primaryTypographyProps={{ fontWeight: 600, fontSize: "0.9375rem" }} />
            </ListItem>
          ))}
        </List>
        <Box sx={{ mt: 3, pt: 2, borderTop: "1px solid", borderColor: "divider" }}>
          <Stack spacing={1.5}>
            <Button variant="outlined" color="primary" fullWidth onClick={() => { setMobileMenuOpen(false); navigate("/login"); }}>
              Sign In
            </Button>
            <Button variant="contained" color="primary" fullWidth onClick={() => { setMobileMenuOpen(false); navigate("/register"); }}>
              Get Started
            </Button>
          </Stack>
        </Box>
      </Drawer>

      {/* 2. HERO SECTION */}
      <Box
        sx={{
          pt: { xs: 8, md: 12 },
          pb: { xs: 8, md: 12 },
          borderBottom: "1px solid",
          borderColor: "divider",
          bgcolor: isDark ? "background.default" : "#ffffff",
        }}
      >
        <Container maxWidth="xl">
          <Grid container spacing={6} alignItems="center">
            <Grid item xs={12} md={6}>
              <Chip
                icon={<VerifiedUserIcon sx={{ fontSize: 16 }} />}
                label="Clinical Medication Intelligence Platform"
                color="primary"
                variant="outlined"
                sx={{ mb: 3, fontWeight: 700 }}
              />

              <Typography
                variant="h2"
                fontWeight="800"
                color="text.primary"
                sx={{
                  fontSize: { xs: "2.25rem", sm: "3rem", md: "3.5rem" },
                  lineHeight: 1.15,
                  mb: 2.5,
                  letterSpacing: "-0.02em",
                }}
              >
                Clear Medication Insights. <br />
                <span style={{ color: isDark ? "#38bdf8" : "#0284c7" }}>Evidence-Grounded Safety.</span>
              </Typography>

              <Typography variant="body1" color="text.secondary" sx={{ lineHeight: 1.7, mb: 4, maxWidth: 540, fontSize: "1.05rem" }}>
                MedIntel AI connects clinical medication data, multi-drug interaction checking, personal medication management, and patient-friendly AI explanations into one trustworthy platform.
              </Typography>

              <Stack direction={{ xs: "column", sm: "row" }} spacing={2}>
                <Button
                  variant="contained"
                  color="primary"
                  size="large"
                  endIcon={<ArrowForwardIcon />}
                  onClick={() => navigate("/register")}
                  sx={{ py: 1.25, px: 3.5, fontWeight: 700 }}
                >
                  Get Started Free
                </Button>
                <Button
                  variant="outlined"
                  color="primary"
                  size="large"
                  onClick={() => scrollToSection("features")}
                  sx={{ py: 1.25, px: 3.5, fontWeight: 700 }}
                >
                  Explore Capabilities
                </Button>
              </Stack>
            </Grid>

            {/* HERO PREVIEW CARD */}
            <Grid item xs={12} md={6}>
              <Card elevation={0} sx={{ p: { xs: 2.5, sm: 3.5 }, bgcolor: "background.paper" }}>
                <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 2.5 }}>
                  <Stack direction="row" spacing={1.5} alignItems="center">
                    <Avatar sx={{ bgcolor: "primary.main", color: "primary.contrastText" }}>
                      <SmartToyIcon />
                    </Avatar>
                    <Box>
                      <Typography variant="subtitle2" fontWeight="700">MedIntel Clinical Assistant</Typography>
                      <Typography variant="caption" color="text.secondary">FDA Structured Labeling Verification</Typography>
                    </Box>
                  </Stack>
                  <Chip label="Live Evidence" color="success" size="small" variant="outlined" sx={{ fontWeight: 700 }} />
                </Box>

                <Box sx={{ p: 2, mb: 2, borderRadius: 2, bgcolor: "background.subtle", border: "1px solid", borderColor: "divider" }}>
                  <Typography variant="caption" fontWeight="700" color="primary" display="block">
                    VERIFIED DRUG-DRUG INQUIRY
                  </Typography>
                  <Typography variant="body2" fontWeight="600" sx={{ mt: 0.5 }}>
                    "Can Aspirin be taken with Warfarin?"
                  </Typography>
                </Box>

                <Box
                  sx={{
                    p: 2,
                    borderRadius: 2,
                    bgcolor: (theme) => theme.palette.mode === "dark" ? "rgba(239, 68, 68, 0.08)" : "rgba(220, 38, 38, 0.04)",
                    border: "1px solid",
                    borderColor: "error.main",
                  }}
                >
                  <Stack direction="row" spacing={1} alignItems="center" sx={{ mb: 1 }}>
                    <ShieldIcon color="error" sx={{ fontSize: 18 }} />
                    <Typography variant="subtitle2" fontWeight="800" color="error.main">
                      HIGH RISK INTERACTION (FDA BOXED WARNING)
                    </Typography>
                  </Stack>
                  <Typography variant="body2" sx={{ lineHeight: 1.6, color: "text.primary" }}>
                    Co-administration increases the risk of severe or fatal hemorrhage. Both agents inhibit hemostasis via complementary mechanisms. Close clinical monitoring is mandatory.
                  </Typography>
                  <Chip label="Cites: U.S. FDA Labeling • DailyMed" size="small" color="error" variant="outlined" sx={{ mt: 1.5, fontSize: "0.6875rem" }} />
                </Box>
              </Card>
            </Grid>
          </Grid>
        </Container>
      </Box>

      {/* 3. VALUE STRIP */}
      <Box sx={{ bgcolor: "background.paper", py: 3, borderBottom: "1px solid", borderColor: "divider" }}>
        <Container maxWidth="xl">
          <Grid container spacing={3} justifyContent="center" alignItems="center">
            {valueStripItems.map((item, idx) => (
              <Grid item xs={12} sm={6} md={3} key={idx}>
                <Stack direction="row" spacing={1.25} alignItems="center" justifyContent="center">
                  <CheckCircleIcon color="success" sx={{ fontSize: 20 }} />
                  <Typography variant="body2" fontWeight="700" color="text.primary">
                    {item}
                  </Typography>
                </Stack>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>

      {/* 4. FEATURES SECTION */}
      <Container id="features" maxWidth="xl" sx={{ py: { xs: 8, md: 12 } }}>
        <Box sx={{ textAlign: "center", mb: 7 }}>
          <Typography variant="caption" fontWeight="800" color="primary" sx={{ textTransform: "uppercase", letterSpacing: "0.05em" }}>
            Platform Features
          </Typography>
          <Typography variant="h3" fontWeight="800" color="text.primary" sx={{ mt: 1, mb: 1.5 }}>
            Comprehensive Medication Safety
          </Typography>
          <Typography variant="body1" color="text.secondary" sx={{ maxWidth: 640, mx: "auto" }}>
            Tools engineered for clarity, accuracy, and patient safety across every interaction.
          </Typography>
        </Box>

        <Grid container spacing={3}>
          {features.map((feat, idx) => (
            <Grid item xs={12} sm={6} md={3} key={idx}>
              <Card
                elevation={0}
                sx={{
                  height: "100%",
                  p: 1.5,
                  transition: "transform 0.15s ease, border-color 0.15s ease",
                  "&:hover": {
                    transform: "translateY(-4px)",
                    borderColor: "primary.main",
                  },
                }}
              >
                <CardContent>
                  <Box sx={{ mb: 2 }}>{feat.icon}</Box>
                  <Typography variant="subtitle1" fontWeight="700" color="text.primary" gutterBottom>
                    {feat.title}
                  </Typography>
                  <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.6 }}>
                    {feat.description}
                  </Typography>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      </Container>

      {/* 5. AI ASSISTANT SECTION */}
      <Box
        id="ai-assistant"
        sx={{
          bgcolor: isDark ? "background.paper" : "background.subtle",
          py: { xs: 8, md: 12 },
          borderTop: "1px solid",
          borderBottom: "1px solid",
          borderColor: "divider",
        }}
      >
        <Container maxWidth="xl">
          <Grid container spacing={6} alignItems="center">
            <Grid item xs={12} md={6}>
              <Typography variant="caption" fontWeight="800" color="secondary" sx={{ textTransform: "uppercase", letterSpacing: "0.05em" }}>
                Grounded Explanation Engine
              </Typography>
              <Typography variant="h3" fontWeight="800" color="text.primary" sx={{ mt: 1, mb: 2 }}>
                MedIntel AI Assistant
              </Typography>
              <Typography variant="body1" color="text.secondary" sx={{ lineHeight: 1.7, mb: 3 }}>
                MedIntel AI translates dense pharmaceutical labeling and pharmacological mechanisms into clear, scannable educational summaries. Every claim is strictly grounded in official sources.
              </Typography>

              <Stack spacing={2} sx={{ mb: 4 }}>
                <Card elevation={0} sx={{ p: 2 }}>
                  <Typography variant="subtitle2" fontWeight="700" color="primary">
                    1. Authoritative Evidence Retrieval
                  </Typography>
                  <Typography variant="body2" color="text.secondary">
                    Live queries against openFDA, DailyMed SPL, and MedlinePlus Connect isolate real-time prescribing details.
                  </Typography>
                </Card>

                <Card elevation={0} sx={{ p: 2 }}>
                  <Typography variant="subtitle2" fontWeight="700" color="secondary">
                    2. Grounded Summarization
                  </Typography>
                  <Typography variant="body2" color="text.secondary">
                    The local LLM synthesizes facts into accessible language without hallucinating unverified claims or fake links.
                  </Typography>
                </Card>
              </Stack>

              <Button
                variant="contained"
                color="primary"
                size="large"
                onClick={() => navigate("/login")}
                sx={{ px: 3.5, fontWeight: 700 }}
              >
                Launch AI Assistant
              </Button>
            </Grid>

            <Grid item xs={12} md={6}>
              <Card elevation={0} sx={{ p: 3, bgcolor: "background.paper" }}>
                <Stack direction="row" spacing={1.5} alignItems="center" sx={{ mb: 2.5 }}>
                  <Avatar sx={{ bgcolor: "secondary.main" }}>
                    <SmartToyIcon />
                  </Avatar>
                  <Box>
                    <Typography variant="subtitle2" fontWeight="700">MedIntel Assistant Session</Typography>
                    <Typography variant="caption" color="text.secondary">Grounded In Verified Records</Typography>
                  </Box>
                </Stack>

                <Box sx={{ p: 2, mb: 2, borderRadius: 2, bgcolor: "background.subtle", border: "1px solid", borderColor: "divider" }}>
                  <Typography variant="caption" color="text.secondary" display="block">User Query</Typography>
                  <Typography variant="body2" fontWeight="600">"What are the boxed warnings for Warfarin?"</Typography>
                </Box>

                <Box sx={{ p: 2, borderRadius: 2, bgcolor: "background.subtle", border: "1px solid", borderColor: "divider" }}>
                  <Typography variant="caption" color="secondary.main" fontWeight="700" display="block">
                    MedIntel Grounded Response
                  </Typography>
                  <Typography variant="body2" sx={{ mt: 0.5, lineHeight: 1.6 }}>
                    Warfarin sodium carries an FDA Boxed Warning regarding major or fatal bleeding risk. Regular monitoring of the patient's International Normalized Ratio (INR) is recommended.
                  </Typography>
                  <Chip label="Citations: openFDA SPL • MedlinePlus" size="small" variant="outlined" sx={{ mt: 1.5, fontSize: "0.6875rem" }} />
                </Box>
              </Card>
            </Grid>
          </Grid>
        </Container>
      </Box>

      {/* 6. PRIVACY & LOCAL ARCHITECTURE */}
      <Container id="privacy" maxWidth="xl" sx={{ py: { xs: 8, md: 12 } }}>
        <Box sx={{ textAlign: "center", mb: 7 }}>
          <Chip icon={<MemoryIcon sx={{ fontSize: 16 }} />} label="Privacy-First Architecture" color="primary" variant="outlined" sx={{ mb: 2, fontWeight: 700 }} />
          <Typography variant="h3" fontWeight="800" color="text.primary" gutterBottom>
            Local-First & Secure by Design
          </Typography>
          <Typography variant="body1" color="text.secondary" sx={{ maxWidth: 680, mx: "auto" }}>
            MedIntel AI is engineered to operate reliably on local hardware with verified database backends.
          </Typography>
        </Box>

        <Grid container spacing={3} justifyContent="center">
          <Grid item xs={12} sm={4}>
            <Card elevation={0} sx={{ p: 3, textAlign: "center", height: "100%" }}>
              <ComputerIcon color="primary" sx={{ fontSize: 36, mb: 1 }} />
              <Typography variant="subtitle1" fontWeight="700" color="text.primary">Local CPU Inference</Typography>
              <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                Executes locally on host CPUs using optimized quantized GGUF weights without required external cloud dependencies.
              </Typography>
            </Card>
          </Grid>

          <Grid item xs={12} sm={4}>
            <Card elevation={0} sx={{ p: 3, textAlign: "center", height: "100%" }}>
              <StorageIcon color="secondary" sx={{ fontSize: 36, mb: 1 }} />
              <Typography variant="subtitle1" fontWeight="700" color="text.primary">PostgreSQL Baseline</Typography>
              <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                Over 3,346 master drugs and 29,939 verified drug-drug interaction pairs serve as an immutable comparison baseline.
              </Typography>
            </Card>
          </Grid>

          <Grid item xs={12} sm={4}>
            <Card elevation={0} sx={{ p: 3, textAlign: "center", height: "100%" }}>
              <LockIcon color="primary" sx={{ fontSize: 36, mb: 1 }} />
              <Typography variant="subtitle1" fontWeight="700" color="text.primary">Data Confidentiality</Typography>
              <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                Patient medication queries and cabinet records remain protected by Spring Security JWT authentication and RBAC.
              </Typography>
            </Card>
          </Grid>
        </Grid>
      </Container>

      {/* 7. CLINICAL SAFETY COMMITMENTS */}
      <Box
        id="safety"
        sx={{
          bgcolor: isDark ? "background.paper" : "background.subtle",
          py: { xs: 8, md: 12 },
          borderTop: "1px solid",
          borderBottom: "1px solid",
          borderColor: "divider",
        }}
      >
        <Container maxWidth="xl">
          <Box sx={{ textAlign: "center", mb: 7 }}>
            <Typography variant="caption" fontWeight="800" color="secondary" sx={{ textTransform: "uppercase", letterSpacing: "0.05em" }}>
              Core Safety Commitments
            </Typography>
            <Typography variant="h3" fontWeight="800" color="text.primary" sx={{ mt: 1, mb: 1.5 }}>
              Engineered Around Patient Safety
            </Typography>
          </Box>

          <Grid container spacing={3}>
            {safetyPrinciples.map((item, idx) => (
              <Grid item xs={12} sm={6} md={3} key={idx}>
                <Card elevation={0} sx={{ p: 2.5, height: "100%" }}>
                  <Box sx={{ mb: 1.5 }}>{item.icon}</Box>
                  <Typography variant="subtitle1" fontWeight="700" color="text.primary" gutterBottom>
                    {item.title}
                  </Typography>
                  <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.6 }}>
                    {item.description}
                  </Typography>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>

      {/* 8. HOW IT WORKS */}
      <Container id="how-it-works" maxWidth="xl" sx={{ py: { xs: 8, md: 12 } }}>
        <Box sx={{ textAlign: "center", mb: 7 }}>
          <Typography variant="caption" fontWeight="800" color="primary" sx={{ textTransform: "uppercase", letterSpacing: "0.05em" }}>
            Pipeline Architecture
          </Typography>
          <Typography variant="h3" fontWeight="800" color="text.primary" sx={{ mt: 1, mb: 1.5 }}>
            How MedIntel Works
          </Typography>
        </Box>

        <Grid container spacing={3}>
          {workflowSteps.map((step, idx) => (
            <Grid item xs={12} sm={6} md={3} key={idx}>
              <Card elevation={0} sx={{ p: 3, height: "100%" }}>
                <Typography variant="h4" fontWeight="800" color="primary.main" sx={{ opacity: 0.35, mb: 1 }}>
                  {step.step}
                </Typography>
                <Typography variant="subtitle1" fontWeight="700" color="text.primary" gutterBottom>
                  {step.name}
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.6 }}>
                  {step.desc}
                </Typography>
              </Card>
            </Grid>
          ))}
        </Grid>
      </Container>

      {/* 9. TECHNOLOGY STACK */}
      <Box
        id="technology"
        sx={{
          bgcolor: isDark ? "background.paper" : "background.subtle",
          py: { xs: 8, md: 12 },
          borderTop: "1px solid",
          borderBottom: "1px solid",
          borderColor: "divider",
        }}
      >
        <Container maxWidth="xl">
          <Box sx={{ textAlign: "center", mb: 7 }}>
            <Typography variant="h3" fontWeight="800" color="text.primary" gutterBottom>
              Production Technology Stack
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Production-tested stack powering MedIntel AI's microservices.
            </Typography>
          </Box>

          <Grid container spacing={2.5} justifyContent="center">
            {techStack.map((tech, idx) => (
              <Grid item xs={12} sm={6} md={2.4} key={idx}>
                <Card elevation={0} sx={{ p: 2.5, textAlign: "center", height: "100%" }}>
                  <Box sx={{ mb: 1 }}>{tech.icon}</Box>
                  <Typography variant="subtitle2" fontWeight="700" color="text.primary">{tech.name}</Typography>
                  <Typography variant="caption" color="text.secondary" display="block">{tech.desc}</Typography>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>

      {/* 10. SECURITY SECTION */}
      <Container maxWidth="xl" sx={{ py: { xs: 8, md: 10 } }}>
        <Card elevation={0} sx={{ p: { xs: 3.5, md: 5 } }}>
          <Grid container spacing={4} alignItems="center">
            <Grid item xs={12} md={8}>
              <Typography variant="h4" fontWeight="800" gutterBottom color="text.primary">
                Enterprise-Grade Security Architecture
              </Typography>
              <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
                MedIntel implements JWT Token Authentication, Role-Based Access Control (RBAC), Password Hashing, Audit Logging, and Database Authorization.
              </Typography>
              <Stack direction="row" spacing={1.5} flexWrap="wrap" useFlexGap sx={{ gap: 1 }}>
                <Chip icon={<LockIcon sx={{ fontSize: 16 }} />} label="JWT Authentication" color="primary" variant="outlined" />
                <Chip icon={<DvrIcon sx={{ fontSize: 16 }} />} label="Security Audit Logging" color="secondary" variant="outlined" />
                <Chip icon={<SecurityIcon sx={{ fontSize: 16 }} />} label="Role-Based Access Control" color="primary" variant="outlined" />
              </Stack>
            </Grid>
          </Grid>
        </Card>
      </Container>

      {/* 11. FOOTER */}
      <Box sx={{ bgcolor: isDark ? "#080e1e" : "#0f172a", color: "grey.400", py: 6, borderTop: "1px solid", borderColor: "divider" }}>
        <Container maxWidth="xl">
          <Grid container spacing={4} sx={{ mb: 4 }}>
            <Grid item xs={12} md={5}>
              <Box sx={{ display: "flex", alignItems: "center", mb: 1.5 }}>
                <LocalHospitalIcon color="primary" sx={{ fontSize: 26, mr: 1 }} />
                <Typography variant="h6" fontWeight="800" color="#ffffff">
                  MEDINTEL.AI
                </Typography>
              </Box>
              <Typography variant="body2" color="grey.400" sx={{ maxWidth: 360, lineHeight: 1.6 }}>
                Personalized Medication Safety & Intelligence Platform powered by verified PostgreSQL baseline data and live U.S. FDA registry retrieval.
              </Typography>
            </Grid>

            <Grid item xs={12} md={7}>
              <Stack direction={{ xs: "column", sm: "row" }} spacing={5} justifyContent="flex-end">
                <Box>
                  <Typography variant="subtitle2" fontWeight="700" color="#ffffff" gutterBottom>
                    Navigation
                  </Typography>
                  <Typography variant="body2" sx={{ cursor: "pointer", mb: 0.8, "&:hover": { color: "#ffffff" } }} onClick={() => scrollToSection("features")}>Features</Typography>
                  <Typography variant="body2" sx={{ cursor: "pointer", mb: 0.8, "&:hover": { color: "#ffffff" } }} onClick={() => scrollToSection("ai-assistant")}>AI Assistant</Typography>
                  <Typography variant="body2" sx={{ cursor: "pointer", mb: 0.8, "&:hover": { color: "#ffffff" } }} onClick={() => scrollToSection("privacy")}>Privacy & Local AI</Typography>
                  <Typography variant="body2" sx={{ cursor: "pointer", "&:hover": { color: "#ffffff" } }} onClick={() => scrollToSection("how-it-works")}>How It Works</Typography>
                </Box>

                <Box>
                  <Typography variant="subtitle2" fontWeight="700" color="#ffffff" gutterBottom>
                    Access
                  </Typography>
                  <Typography variant="body2" sx={{ cursor: "pointer", mb: 0.8, "&:hover": { color: "#ffffff" } }} onClick={() => navigate("/login")}>Sign In</Typography>
                  <Typography variant="body2" sx={{ cursor: "pointer", "&:hover": { color: "#ffffff" } }} onClick={() => navigate("/register")}>Create Account</Typography>
                </Box>
              </Stack>
            </Grid>
          </Grid>

          <Divider sx={{ borderColor: "rgba(255,255,255,0.08)", mb: 3 }} />

          <Typography variant="caption" display="block" textAlign="center" color="grey.500">
            MedIntel is an educational medication safety and intelligence platform. It does not replace professional medical advice, clinical diagnosis, or treatment.
          </Typography>
        </Container>
      </Box>
    </Box>
  );
}

export default Home;