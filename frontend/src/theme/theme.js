import { createTheme } from "@mui/material/styles";

export const getAppTheme = (mode) => {
  const isDark = mode === "dark";

  return createTheme({
    palette: {
      mode,
      primary: {
        main: isDark ? "#38bdf8" : "#0284c7", // Accessible Medical Sky Blue
        light: "#7dd3fc",
        dark: "#0369a1",
        subtle: isDark ? "rgba(56, 189, 248, 0.12)" : "rgba(2, 132, 199, 0.08)",
        contrastText: isDark ? "#0f172a" : "#ffffff",
      },
      secondary: {
        main: isDark ? "#a78bfa" : "#7c3aed", // Restrained Clinical Purple Accent
        light: "#c4b5fd",
        dark: "#5b21b6",
        subtle: isDark ? "rgba(167, 139, 250, 0.12)" : "rgba(124, 58, 237, 0.08)",
        contrastText: "#ffffff",
      },
      background: {
        default: isDark ? "#0b1329" : "#f8fafc",
        paper: isDark ? "#131f37" : "#ffffff",
        subtle: isDark ? "#1a2947" : "#f1f5f9",
        card: isDark ? "#15223c" : "#ffffff",
      },
      text: {
        primary: isDark ? "#f8fafc" : "#0f172a",
        secondary: isDark ? "#94a3b8" : "#475569",
        muted: isDark ? "#64748b" : "#94a3b8",
      },
      success: {
        main: isDark ? "#34d399" : "#10b981",
        light: "#6ee7b7",
        dark: "#059669",
        subtle: isDark ? "rgba(52, 211, 153, 0.12)" : "rgba(16, 185, 129, 0.08)",
        contrastText: isDark ? "#064e3b" : "#ffffff",
      },
      warning: {
        main: isDark ? "#fbbf24" : "#d97706",
        light: "#fde68a",
        dark: "#b45309",
        subtle: isDark ? "rgba(251, 191, 36, 0.12)" : "rgba(217, 119, 6, 0.08)",
        contrastText: isDark ? "#78350f" : "#ffffff",
      },
      error: {
        main: isDark ? "#f87171" : "#dc2626",
        light: "#fca5a5",
        dark: "#991b1b",
        subtle: isDark ? "rgba(248, 113, 113, 0.12)" : "rgba(220, 38, 38, 0.08)",
        contrastText: "#ffffff",
      },
      info: {
        main: isDark ? "#38bdf8" : "#0284c7",
        light: "#7dd3fc",
        dark: "#0369a1",
        subtle: isDark ? "rgba(56, 189, 248, 0.12)" : "rgba(2, 132, 199, 0.08)",
        contrastText: "#ffffff",
      },
      divider: isDark ? "rgba(255, 255, 255, 0.08)" : "#e2e8f0",
      action: {
        hover: isDark ? "rgba(255, 255, 255, 0.04)" : "rgba(0, 0, 0, 0.03)",
        selected: isDark ? "rgba(56, 189, 248, 0.12)" : "rgba(2, 132, 199, 0.08)",
      },
    },
    typography: {
      fontFamily: [
        "Inter",
        "-apple-system",
        "BlinkMacSystemFont",
        '"Segoe UI"',
        "Roboto",
        "sans-serif",
      ].join(","),
      h1: { fontWeight: 800, letterSpacing: "-0.025em" },
      h2: { fontWeight: 700, letterSpacing: "-0.02em" },
      h3: { fontWeight: 700, letterSpacing: "-0.015em" },
      h4: { fontWeight: 700, letterSpacing: "-0.01em" },
      h5: { fontWeight: 600, letterSpacing: "-0.005em" },
      h6: { fontWeight: 600 },
      subtitle1: { fontWeight: 500, lineHeight: 1.5 },
      subtitle2: { fontWeight: 600, lineHeight: 1.4 },
      body1: { lineHeight: 1.6 },
      body2: { lineHeight: 1.5 },
      button: { textTransform: "none", fontWeight: 600 },
    },
    shape: {
      borderRadius: 10,
    },
    components: {
      MuiCssBaseline: {
        styleOverrides: {
          body: {
            scrollbarColor: isDark ? "#334155 #0b1329" : "#cbd5e1 #f8fafc",
            "&::-webkit-scrollbar, & *::-webkit-scrollbar": {
              width: 8,
              height: 8,
            },
            "&::-webkit-scrollbar-thumb, & *::-webkit-scrollbar-thumb": {
              borderRadius: 4,
              backgroundColor: isDark ? "#334155" : "#cbd5e1",
            },
          },
        },
      },
      MuiCard: {
        styleOverrides: {
          root: {
            backgroundImage: "none",
            borderRadius: 12,
            border: isDark ? "1px solid rgba(255, 255, 255, 0.08)" : "1px solid #e2e8f0",
            boxShadow: isDark
              ? "0 1px 3px 0 rgba(0, 0, 0, 0.3)"
              : "0 1px 3px 0 rgba(0, 0, 0, 0.04), 0 1px 2px -1px rgba(0, 0, 0, 0.04)",
            transition: "border-color 0.15s ease, box-shadow 0.15s ease",
          },
        },
      },
      MuiPaper: {
        styleOverrides: {
          root: {
            backgroundImage: "none",
          },
        },
      },
      MuiButton: {
        styleOverrides: {
          root: {
            borderRadius: 8,
            padding: "8px 16px",
            boxShadow: "none",
            fontWeight: 600,
            fontSize: "0.875rem",
            "&:hover": {
              boxShadow: "none",
            },
            "&:focus-visible": {
              outline: isDark ? "2px solid #38bdf8" : "2px solid #0284c7",
              outlineOffset: 2,
            },
          },
          sizeSmall: {
            padding: "5px 12px",
            fontSize: "0.8125rem",
          },
          sizeLarge: {
            padding: "10px 22px",
            fontSize: "0.9375rem",
          },
          containedPrimary: {
            backgroundColor: isDark ? "#38bdf8" : "#0284c7",
            color: isDark ? "#0b1329" : "#ffffff",
            "&:hover": {
              backgroundColor: isDark ? "#7dd3fc" : "#0369a1",
            },
          },
        },
      },
      MuiChip: {
        styleOverrides: {
          root: {
            borderRadius: 6,
            fontWeight: 600,
            fontSize: "0.75rem",
          },
          sizeSmall: {
            height: 22,
          },
        },
      },
      MuiOutlinedInput: {
        styleOverrides: {
          root: {
            borderRadius: 8,
            backgroundColor: isDark ? "rgba(255, 255, 255, 0.02)" : "#ffffff",
            "& .MuiOutlinedInput-notchedOutline": {
              borderColor: isDark ? "rgba(255, 255, 255, 0.12)" : "#cbd5e1",
            },
            "&:hover .MuiOutlinedInput-notchedOutline": {
              borderColor: isDark ? "#38bdf8" : "#0284c7",
            },
            "&.Mui-focused .MuiOutlinedInput-notchedOutline": {
              borderColor: isDark ? "#38bdf8" : "#0284c7",
              borderWidth: "1.5px",
            },
          },
          input: {
            padding: "10px 14px",
            fontSize: "0.9375rem",
          },
        },
      },
      MuiTableCell: {
        styleOverrides: {
          root: {
            borderBottom: isDark ? "1px solid rgba(255, 255, 255, 0.06)" : "1px solid #f1f5f9",
            padding: "12px 16px",
            fontSize: "0.875rem",
          },
          head: {
            fontWeight: 700,
            backgroundColor: isDark ? "#1a2947" : "#f8fafc",
            color: isDark ? "#94a3b8" : "#475569",
            textTransform: "uppercase",
            fontSize: "0.75rem",
            letterSpacing: "0.05em",
          },
        },
      },
      MuiAlert: {
        styleOverrides: {
          root: {
            borderRadius: 8,
            fontSize: "0.875rem",
          },
        },
      },
      MuiDialog: {
        styleOverrides: {
          paper: {
            borderRadius: 12,
            border: isDark ? "1px solid rgba(255, 255, 255, 0.1)" : "1px solid #e2e8f0",
          },
        },
      },
      MuiTooltip: {
        styleOverrides: {
          tooltip: {
            backgroundColor: isDark ? "#1e293b" : "#0f172a",
            color: "#ffffff",
            fontSize: "0.75rem",
            fontWeight: 500,
            borderRadius: 6,
            padding: "6px 10px",
          },
        },
      },
    },
  });
};