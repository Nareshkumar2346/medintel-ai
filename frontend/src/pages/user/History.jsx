import { useState, useEffect } from "react";
import {
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  Divider,
  InputAdornment,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TextField,
  Typography,
} from "@mui/material";

import HistoryIcon from "@mui/icons-material/History";
import DeleteSweepIcon from "@mui/icons-material/DeleteSweep";
import SearchIcon from "@mui/icons-material/Search";
import SmartToyIcon from "@mui/icons-material/SmartToy";
import CompareArrowsIcon from "@mui/icons-material/CompareArrows";
import MedicationIcon from "@mui/icons-material/Medication";

import { useNavigate } from "react-router-dom";

function History() {
  const navigate = useNavigate();

  const [historyItems, setHistoryItems] = useState([
    { id: 1, type: "Search", query: "Paracetamol 500mg", timestamp: "Today, 02:15 PM", details: "Viewed dosage & side effects" },
    { id: 2, type: "AI Request", query: "Explain Amoxicillin precautions", timestamp: "Today, 01:40 PM", details: "MedIntel AI explanation generated" },
    { id: 3, type: "Interaction Check", query: "Aspirin ⚡ Warfarin", timestamp: "Yesterday, 04:20 PM", details: "Severity: High Risk evaluated" },
    { id: 4, type: "Search", query: "Ibuprofen", timestamp: "2 days ago", details: "Saved to Personal Cabinet" },
  ]);

  const [searchTerm, setSearchTerm] = useState("");

  const filteredItems = historyItems.filter(
    (item) =>
      item.query.toLowerCase().includes(searchTerm.toLowerCase()) ||
      item.type.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const handleClearHistory = () => {
    if (window.confirm("Clear your search and query history?")) {
      setHistoryItems([]);
    }
  };

  const getIcon = (type) => {
    if (type.includes("AI")) return <SmartToyIcon color="secondary" />;
    if (type.includes("Interaction")) return <CompareArrowsIcon color="warning" />;
    return <MedicationIcon color="primary" />;
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 4, flexWrap: "wrap", gap: 2 }}>
        <Box sx={{ display: "flex", alignItems: "center" }}>
          <HistoryIcon color="primary" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="800" color="primary">
              Medication Query & Search History
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Privacy-first log of your recent medication searches, MedIntel AI queries, and interaction evaluations.
            </Typography>
          </Box>
        </Box>

        {historyItems.length > 0 && (
          <Button
            variant="outlined"
            color="error"
            startIcon={<DeleteSweepIcon />}
            onClick={handleClearHistory}
            sx={{ borderRadius: 2, px: 2.5, fontWeight: 600 }}
          >
            Clear History
          </Button>
        )}
      </Box>

      {/* SEARCH BAR */}
      <Box sx={{ mb: 3, maxWidth: 600 }}>
        <TextField
          fullWidth
          placeholder="Filter history by query, drug name, or entry type..."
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

      {/* HISTORY TABLE CARD */}
      <Card elevation={0} sx={{ borderRadius: 3, border: "1px solid", borderColor: "divider", overflow: "hidden" }}>
        <CardContent sx={{ p: 0 }}>
          <TableContainer>
            <Table>
              <TableHead sx={{ bgcolor: "background.subtle" }}>
                <TableRow>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Type</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Query / Medication</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Details & Context</Typography></TableCell>
                  <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Timestamp</Typography></TableCell>
                  <TableCell align="center"><Typography fontWeight="700" variant="subtitle2" color="primary">Action</Typography></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {filteredItems.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={5} align="center" sx={{ py: 6 }}>
                      <Typography variant="body1" color="text.secondary" fontWeight="600">
                        No history records found.
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  filteredItems.map((item) => (
                    <TableRow key={item.id} hover sx={{ transition: "background-color 0.15s ease" }}>
                      <TableCell>
                        <Box sx={{ display: "flex", alignItems: "center" }}>
                          {getIcon(item.type)}
                          <Chip label={item.type} size="small" variant="outlined" sx={{ ml: 1.5, fontWeight: 700 }} />
                        </Box>
                      </TableCell>
                      <TableCell sx={{ fontWeight: 700 }}>{item.query}</TableCell>
                      <TableCell color="text.secondary">{item.details}</TableCell>
                      <TableCell sx={{ whiteSpace: "nowrap" }}>{item.timestamp}</TableCell>
                      <TableCell align="center">
                        <Button
                          size="small"
                          variant="outlined"
                          color="primary"
                          sx={{ borderRadius: 2, fontWeight: 600, px: 2 }}
                          onClick={() => {
                            if (item.type.includes("AI")) navigate("/ai");
                            else if (item.type.includes("Interaction")) navigate("/interactions");
                            else navigate("/drugs");
                          }}
                        >
                          Revisit
                        </Button>
                      </TableCell>
                    </TableRow>
                  ))
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
}

export default History;
