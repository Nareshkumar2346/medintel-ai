import { useEffect, useState } from "react";
import {
  Alert,
  Box,
  Button,
  Chip,
  CircularProgress,
  Divider,
  Grid,
  IconButton,
  InputAdornment,
  Paper,
  TextField,
  Typography,
} from "@mui/material";

import AccountCircleIcon from "@mui/icons-material/AccountCircle";
import LockIcon from "@mui/icons-material/Lock";
import LogoutIcon from "@mui/icons-material/Logout";
import SecurityIcon from "@mui/icons-material/Security";
import Visibility from "@mui/icons-material/Visibility";
import VisibilityOff from "@mui/icons-material/VisibilityOff";

import { useSelector, useDispatch } from "react-redux";
import { useNavigate } from "react-router-dom";
import { logout } from "../../redux/slices/authSlice";

import {
  getUserByEmail,
  updateUser,
  changePassword,
} from "../../services/userService";

function Profile() {
  const dispatch = useDispatch();
  const navigate = useNavigate();

  const { user } = useSelector((state) => state.auth);

  const [profile, setProfile] = useState(null);

  // Profile Edit State
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [profileMessage, setProfileMessage] = useState("");
  const [profileError, setProfileError] = useState("");

  // Password Change State
  const [oldPassword, setOldPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [showOldPassword, setShowOldPassword] = useState(false);
  const [showNewPassword, setShowNewPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [passwordSaving, setPasswordSaving] = useState(false);
  const [passwordMessage, setPasswordMessage] = useState("");
  const [passwordError, setPasswordError] = useState("");

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    try {
      setLoading(true);
      setProfileError("");
      setProfileMessage("");

      const currentEmail =
        user?.email || localStorage.getItem("email");

      if (!currentEmail) {
        setProfileError("Unable to identify the logged-in user.");
        return;
      }

      const response = await getUserByEmail(currentEmail);
      const userData = response.data;

      setProfile(userData);
      setFullName(userData.fullName || "");
      setEmail(userData.email || "");
    } catch (error) {
      console.error("PROFILE LOAD FAILED:", error);
      setProfileError(
        error.response?.data?.message || "Unable to load profile."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleUpdateProfile = async (e) => {
    e.preventDefault();
    if (!fullName.trim()) {
      setProfileError("Full name is required.");
      setProfileMessage("");
      return;
    }

    if (!profile?.id) {
      setProfileError("User information is unavailable.");
      return;
    }

    try {
      setSaving(true);
      setProfileError("");
      setProfileMessage("");

      const response = await updateUser(profile.id, {
        fullName: fullName.trim(),
        email: email,
      });

      setProfile(response.data);
      setProfileMessage("Profile updated successfully.");
    } catch (error) {
      console.error("PROFILE UPDATE FAILED:", error);
      setProfileError(
        error.response?.data?.message || "Unable to update profile."
      );
    } finally {
      setSaving(false);
    }
  };

  const handleChangePassword = async (e) => {
    e.preventDefault();
    if (!oldPassword || !newPassword || !confirmPassword) {
      setPasswordError("All password fields are required.");
      setPasswordMessage("");
      return;
    }

    if (newPassword !== confirmPassword) {
      setPasswordError("New passwords do not match.");
      setPasswordMessage("");
      return;
    }

    if (newPassword.length < 6) {
      setPasswordError("New password must be at least 6 characters long.");
      setPasswordMessage("");
      return;
    }

    try {
      setPasswordSaving(true);
      setPasswordError("");
      setPasswordMessage("");

      await changePassword({
        email: email,
        oldPassword: oldPassword,
        newPassword: newPassword,
      });

      setPasswordMessage("Password updated successfully.");
      setOldPassword("");
      setNewPassword("");
      setConfirmPassword("");
    } catch (error) {
      console.error("PASSWORD CHANGE FAILED:", error);
      setPasswordError(
        error.response?.data?.message || "Failed to change password. Verify current password."
      );
    } finally {
      setPasswordSaving(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("email");
    localStorage.removeItem("role");
    dispatch(logout());
    navigate("/login");
  };

  if (loading) {
    return (
      <Box sx={{ display: "flex", justifyContent: "center", my: 8 }}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box
      sx={{
        width: "100%",
        maxWidth: 900,
        mx: "auto",
        px: { xs: 2, sm: 3, md: 4 },
        py: 4,
      }}
    >
      <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center", mb: 3 }}>
        <Box sx={{ display: "flex", alignItems: "center" }}>
          <AccountCircleIcon color="primary" sx={{ fontSize: 44, mr: 1.5 }} />
          <Box>
            <Typography variant="h4" fontWeight="bold" color="primary">
              My Profile & Security
            </Typography>

            <Typography variant="body2" color="text.secondary">
              Manage personal account details and update your login password.
            </Typography>
          </Box>
        </Box>

        <Button
          variant="outlined"
          color="error"
          startIcon={<LogoutIcon />}
          onClick={handleLogout}
        >
          Logout
        </Button>
      </Box>

      <Grid container spacing={3}>
        {/* PERSONAL DETAILS FORM */}
        <Grid item xs={12} md={6}>
          <Paper elevation={0} sx={{ p: { xs: 3, sm: 4 }, borderRadius: 3, border: "1px solid", borderColor: "divider", height: "100%" }}>
            <Box sx={{ display: "flex", alignItems: "center", justifyContent: "space-between", mb: 2 }}>
              <Typography variant="h6" fontWeight="bold">
                Account Information
              </Typography>
              <Chip
                label={profile?.role || "USER"}
                color={profile?.role === "ADMIN" ? "secondary" : "primary"}
                sx={{ fontWeight: "bold" }}
              />
            </Box>

            <Divider sx={{ mb: 3 }} />

            <form onSubmit={handleUpdateProfile}>
              <TextField
                fullWidth
                label="Full Name"
                value={fullName}
                onChange={(e) => {
                  setFullName(e.target.value);
                  setProfileError("");
                  setProfileMessage("");
                }}
                sx={{ mb: 3 }}
              />

              <TextField
                fullWidth
                label="Registered Email Address"
                value={email}
                disabled
                helperText="Email address cannot be changed."
                sx={{ mb: 3 }}
              />

              <TextField
                fullWidth
                label="Assigned System Role"
                value={profile?.role || "USER"}
                disabled
                sx={{ mb: 3 }}
              />

              {profileError && <Alert severity="error" sx={{ mb: 2 }}>{profileError}</Alert>}
              {profileMessage && <Alert severity="success" sx={{ mb: 2 }}>{profileMessage}</Alert>}

              <Button
                type="submit"
                variant="contained"
                disabled={saving}
                sx={{ borderRadius: 2, px: 3 }}
              >
                {saving ? <CircularProgress size={22} color="inherit" /> : "Save Profile Details"}
              </Button>
            </form>
          </Paper>
        </Grid>

        {/* CHANGE PASSWORD FORM */}
        <Grid item xs={12} md={6}>
          <Paper elevation={0} sx={{ p: { xs: 3, sm: 4 }, borderRadius: 3, border: "1px solid", borderColor: "divider", height: "100%" }}>
            <Box sx={{ display: "flex", alignItems: "center", mb: 2 }}>
              <LockIcon color="secondary" sx={{ mr: 1 }} />
              <Typography variant="h6" fontWeight="bold">
                Security & Password
              </Typography>
            </Box>

            <Divider sx={{ mb: 3 }} />

            <form onSubmit={handleChangePassword}>
              <TextField
                fullWidth
                type={showOldPassword ? "text" : "password"}
                label="Current Password"
                value={oldPassword}
                onChange={(e) => {
                  setOldPassword(e.target.value);
                  setPasswordError("");
                  setPasswordMessage("");
                }}
                sx={{ mb: 3 }}
                InputProps={{
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton
                        type="button"
                        aria-label={showOldPassword ? "Hide password" : "Show password"}
                        onClick={() => setShowOldPassword((prev) => !prev)}
                        onMouseDown={(e) => e.preventDefault()}
                        edge="end"
                        sx={{ color: "text.secondary" }}
                      >
                        {showOldPassword ? <VisibilityOff /> : <Visibility />}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
              />

              <TextField
                fullWidth
                type={showNewPassword ? "text" : "password"}
                label="New Password"
                value={newPassword}
                onChange={(e) => {
                  setNewPassword(e.target.value);
                  setPasswordError("");
                  setPasswordMessage("");
                }}
                sx={{ mb: 3 }}
                InputProps={{
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton
                        type="button"
                        aria-label={showNewPassword ? "Hide password" : "Show password"}
                        onClick={() => setShowNewPassword((prev) => !prev)}
                        onMouseDown={(e) => e.preventDefault()}
                        edge="end"
                        sx={{ color: "text.secondary" }}
                      >
                        {showNewPassword ? <VisibilityOff /> : <Visibility />}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
              />

              <TextField
                fullWidth
                type={showConfirmPassword ? "text" : "password"}
                label="Confirm New Password"
                value={confirmPassword}
                onChange={(e) => {
                  setConfirmPassword(e.target.value);
                  setPasswordError("");
                  setPasswordMessage("");
                }}
                sx={{ mb: 3 }}
                InputProps={{
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton
                        type="button"
                        aria-label={showConfirmPassword ? "Hide password" : "Show password"}
                        onClick={() => setShowConfirmPassword((prev) => !prev)}
                        onMouseDown={(e) => e.preventDefault()}
                        edge="end"
                        sx={{ color: "text.secondary" }}
                      >
                        {showConfirmPassword ? <VisibilityOff /> : <Visibility />}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
              />

              {passwordError && <Alert severity="error" sx={{ mb: 2 }}>{passwordError}</Alert>}
              {passwordMessage && <Alert severity="success" sx={{ mb: 2 }}>{passwordMessage}</Alert>}

              <Button
                type="submit"
                variant="contained"
                color="secondary"
                disabled={passwordSaving}
                sx={{ borderRadius: 2, px: 3 }}
              >
                {passwordSaving ? <CircularProgress size={22} color="inherit" /> : "Update Password"}
              </Button>
            </form>

            <Box sx={{ display: "flex", alignItems: "center", mt: 4, bgcolor: "background.subtle", p: 2, borderRadius: 2.5, border: "1px solid", borderColor: "divider" }}>
              <SecurityIcon color="success" sx={{ mr: 1.5 }} />
              <Typography variant="caption" color="text.secondary">
                Passwords are securely encrypted using BCrypt standard. Passwords are never stored or transmitted in plain text.
              </Typography>
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
}

export default Profile;