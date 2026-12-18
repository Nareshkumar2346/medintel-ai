import {
  Accordion,
  AccordionDetails,
  AccordionSummary,
  Alert,
  Box,
  Card,
  CardContent,
  Grid,
  Paper,
  Typography,
} from "@mui/material";

import HealthAndSafetyIcon from "@mui/icons-material/HealthAndSafety";
import ExpandMoreIcon from "@mui/icons-material/ExpandMore";
import WarningAmberIcon from "@mui/icons-material/WarningAmber";
import LocalHospitalIcon from "@mui/icons-material/LocalHospital";
import VerifiedIcon from "@mui/icons-material/Verified";
import SmartToyIcon from "@mui/icons-material/SmartToy";

function SafetyCenter() {
  const safetySections = [
    {
      title: "1. Medication Safety Basics",
      icon: <VerifiedIcon color="primary" />,
      content:
        "Always take medications exactly as prescribed by your licensed healthcare provider. Keep an accurate, up-to-date list of all prescription drugs, over-the-counter medicines, vitamins, and herbal supplements you consume.",
    },
    {
      title: "2. Dosage Awareness & Schedule Discipline",
      icon: <HealthAndSafetyIcon color="success" />,
      content:
        "Never alter your dosage or skip doses without consulting your doctor. If you accidentally miss a dose, follow your doctor's instructions or consult a pharmacist—never double up on doses to catch up.",
    },
    {
      title: "3. Drug-Drug Interaction Awareness",
      icon: <WarningAmberIcon color="warning" />,
      content:
        "Certain medications interact with one another, altering therapeutic efficacy or triggering toxic side effects. Always check cross-interactions using MedIntel's Interaction Checker before starting a new medicine.",
    },
    {
      title: "4. Common Medication Errors to Avoid",
      icon: <WarningAmberIcon color="error" />,
      content:
        "Avoid taking medicines prescribed for someone else. Store medications in their original containers away from extreme heat, moisture, and children. Double-check expiration dates regularly.",
    },
    {
      title: "5. When to Contact Emergency Care",
      icon: <LocalHospitalIcon color="error" />,
      content:
        "Seek immediate emergency medical attention if you experience severe allergic reactions (anaphylaxis, facial swelling, difficulty breathing), sudden chest pain, severe dizziness, or toxic symptoms.",
    },
    {
      title: "6. MedIntel AI Safety Guidelines & Disclaimers",
      icon: <SmartToyIcon color="secondary" />,
      content:
        "MedIntel AI utilizes verified medical data to simplify medication information. AI responses are strictly educational and must never replace direct clinical evaluation from your physician or pharmacist.",
    },
  ];

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HERO HEADER */}
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: "flex", alignItems: "center", mb: 1 }}>
          <HealthAndSafetyIcon color="success" sx={{ fontSize: 48, mr: 2 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              Medication Safety & Educational Center
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Essential clinical guidelines for safe medication administration, dosage compliance, and interaction risks.
            </Typography>
          </Box>
        </Box>
      </Box>

      {/* ALERT BANNER */}
      <Alert
        severity="info"
        icon={<HealthAndSafetyIcon sx={{ fontSize: 26 }} />}
        sx={{ mb: 4, borderRadius: 3, p: 2, border: "1px solid", borderColor: "divider", bgcolor: "info.subtle" }}
      >
        <Typography variant="body1" fontWeight="700" color="info.dark">
          Important Clinical Reminder
        </Typography>
        <Typography variant="body2" color="text.primary" sx={{ mt: 0.5 }}>
          This center provides general pharmaceutical education based on verified clinical principles. For specific personal medical decisions, always consult your physician or licensed pharmacist.
        </Typography>
      </Alert>

      {/* GRID CARDS */}
      <Grid container spacing={3} sx={{ mb: 5 }}>
        {safetySections.map((sec, idx) => (
          <Grid item xs={12} md={6} key={idx}>
            <Card
              elevation={0}
              sx={{
                height: "100%",
                borderRadius: 3,
                border: "1px solid",
                borderColor: "divider",
                transition: "all 0.2s ease",
                "&:hover": { transform: "translateY(-3px)", boxShadow: (theme) => theme.shadows[4] },
              }}
            >
              <CardContent sx={{ p: 3 }}>
                <Box sx={{ display: "flex", alignItems: "center", mb: 2 }}>
                  <Box sx={{ p: 1.5, borderRadius: 2, bgcolor: "background.subtle", mr: 2, display: "flex" }}>
                    {sec.icon}
                  </Box>
                  <Typography variant="h6" fontWeight="700">
                    {sec.title}
                  </Typography>
                </Box>
                <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.7, fontSize: "0.95rem" }}>
                  {sec.content}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* ACCORDION FAQ */}
      <Paper elevation={0} sx={{ p: { xs: 3, sm: 4 }, borderRadius: 3, border: "1px solid", borderColor: "divider" }}>
        <Typography variant="h5" fontWeight="800" color="primary" gutterBottom sx={{ mb: 3 }}>
          Frequently Asked Medication Questions
        </Typography>

        <Accordion elevation={0} sx={{ borderBottom: "1px solid", borderColor: "divider", "&:before": { display: "none" } }}>
          <AccordionSummary expandIcon={<ExpandMoreIcon color="primary" />}>
            <Typography fontWeight="800" variant="subtitle1">Can I take medications with alcohol or grapefruit juice?</Typography>
          </AccordionSummary>
          <AccordionDetails>
            <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.7 }}>
              Certain drugs (such as statins, blood pressure medications, and sedatives) interact dangerously with alcohol or grapefruit juice. Grapefruit juice inhibits metabolic CYP3A4 enzymes in the intestine, leading to toxic drug accumulation in blood plasma.
            </Typography>
          </AccordionDetails>
        </Accordion>

        <Accordion elevation={0} sx={{ borderBottom: "1px solid", borderColor: "divider", "&:before": { display: "none" } }}>
          <AccordionSummary expandIcon={<ExpandMoreIcon color="primary" />}>
            <Typography fontWeight="800" variant="subtitle1">What should I do if I experience unexpected side effects?</Typography>
          </AccordionSummary>
          <AccordionDetails>
            <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.7 }}>
              Document the exact side effect timing and severity immediately. Contact your prescribing physician or pharmacist before taking your next scheduled dose. Never stop critical prescription medications abruptly without medical guidance.
            </Typography>
          </AccordionDetails>
        </Accordion>

        <Accordion elevation={0} sx={{ "&:before": { display: "none" } }}>
          <AccordionSummary expandIcon={<ExpandMoreIcon color="primary" />}>
            <Typography fontWeight="800" variant="subtitle1">How does MedIntel AI ensure medical data safety?</Typography>
          </AccordionSummary>
          <AccordionDetails>
            <Typography variant="body2" color="text.secondary" sx={{ lineHeight: 1.7 }}>
              MedIntel AI contextually grounds responses using verified PostgreSQL database records. It never invents synthetic interactions, drug dosages, or contraindications, and includes permanent medical disclaimers on every result.
            </Typography>
          </AccordionDetails>
        </Accordion>
      </Paper>
    </Box>
  );
}

export default SafetyCenter;
