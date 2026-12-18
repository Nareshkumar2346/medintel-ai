import { Box, Typography } from "@mui/material";

function Footer() {
  return (
    <Box
      sx={{
        mt: 5,
        py: 2,
        textAlign: "center",
        backgroundColor: "#1976D2",
        color: "#fff",
      }}
    >
      <Typography variant="body2">
        © 2026 MedIntel. All Rights Reserved.
      </Typography>
    </Box>
  );
}

export default Footer;