import {
  Box,
  Button,
  Card,
  CardContent,
  CircularProgress,
  Chip,
  Dialog,
  DialogActions,
  DialogContent,
  DialogContentText,
  DialogTitle,
  IconButton,
  InputAdornment,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TextField,
  Typography,
} from "@mui/material";

import ArrowBackIcon from "@mui/icons-material/ArrowBack";
import DeleteIcon from "@mui/icons-material/Delete";
import VisibilityIcon from "@mui/icons-material/Visibility";
import SearchIcon from "@mui/icons-material/Search";

import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import { getAllUsers, deleteUser } from "../../services/adminService";

function UserManagement() {
  const navigate = useNavigate();

  const [users, setUsers] = useState([]);
  const [filteredUsers, setFilteredUsers] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Modal states
  const [selectedUser, setSelectedUser] = useState(null);
  const [viewDialogOpen, setViewDialogOpen] = useState(false);
  const [deleteDialogOpen, setDeleteDialogOpen] = useState(false);
  const [deleting, setDeleting] = useState(false);

  const loadUsers = async () => {
    try {
      setLoading(true);
      setError("");
      const response = await getAllUsers();
      const list = response.data || [];
      setUsers(list);
      setFilteredUsers(list);
    } catch (err) {
      console.error("Failed to load users:", err);
      setError(err.response?.data?.message || "Unable to load registered users.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadUsers();
  }, []);

  useEffect(() => {
    if (!searchTerm) {
      setFilteredUsers(users);
    } else {
      const lower = searchTerm.toLowerCase();
      setFilteredUsers(
        users.filter(
          (u) =>
            u.fullName?.toLowerCase().includes(lower) ||
            u.email?.toLowerCase().includes(lower) ||
            u.role?.toLowerCase().includes(lower)
        )
      );
    }
  }, [searchTerm, users]);

  const handleOpenView = (user) => {
    setSelectedUser(user);
    setViewDialogOpen(true);
  };

  const handleOpenDelete = (user) => {
    setSelectedUser(user);
    setDeleteDialogOpen(true);
  };

  const handleDeleteUser = async () => {
    if (!selectedUser) return;
    try {
      setDeleting(true);
      await deleteUser(selectedUser.id);
      setDeleteDialogOpen(false);
      setSelectedUser(null);
      loadUsers();
    } catch (err) {
      console.error("Failed to delete user:", err);
      alert(err.response?.data?.message || "Failed to delete user.");
    } finally {
      setDeleting(false);
    }
  };

  return (
    <Box sx={{ width: "100%", maxWidth: 1300, mx: "auto" }}>
      {/* HEADER */}
      <Box
        sx={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          mb: 3,
          flexWrap: "wrap",
          gap: 2,
        }}
      >
        <Typography variant="h4" fontWeight="800" color="primary">
          User Account Management
        </Typography>
        <Button
          variant="outlined"
          color="primary"
          startIcon={<ArrowBackIcon />}
          onClick={() => navigate("/admin")}
          sx={{ borderRadius: 2.5, fontWeight: 700, px: 3 }}
        >
          Back to Admin
        </Button>
      </Box>

      <Typography variant="body1" color="text.secondary" sx={{ mb: 4 }}>
        Inspect registered user accounts, view security roles (`USER` / `ADMIN`), and manage system credentials.
      </Typography>

      {/* SEARCH BAR */}
      <Box sx={{ mb: 3 }}>
        <TextField
          placeholder="Search by full name, email address, or assigned role..."
          variant="outlined"
          fullWidth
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

      {/* LOADING */}
      {loading && (
        <Box sx={{ display: "flex", justifyContent: "center", my: 6 }}>
          <CircularProgress color="primary" />
        </Box>
      )}

      {/* ERROR */}
      {!loading && error && (
        <Alert severity="error" sx={{ mb: 3, borderRadius: 3 }}>
          {error}
        </Alert>
      )}

      {/* TABLE */}
      {!loading && !error && (
        <Card elevation={0} sx={{ borderRadius: 3, border: "1px solid", borderColor: "divider", overflow: "hidden" }}>
          <CardContent sx={{ p: 0 }}>
            <TableContainer>
              <Table>
                <TableHead sx={{ bgcolor: "background.subtle" }}>
                  <TableRow>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">ID</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Full Name</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">Email Address</Typography></TableCell>
                    <TableCell><Typography fontWeight="700" variant="subtitle2" color="primary">System Role</Typography></TableCell>
                    <TableCell align="center"><Typography fontWeight="700" variant="subtitle2" color="primary">Actions</Typography></TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {filteredUsers.length === 0 ? (
                    <TableRow>
                      <TableCell colSpan={5} align="center" sx={{ py: 6 }}>
                        <Typography variant="body1" color="text.secondary" fontWeight="600">
                          No registered users found matching search criteria.
                        </Typography>
                      </TableCell>
                    </TableRow>
                  ) : (
                    filteredUsers.map((user) => (
                      <TableRow key={user.id} hover sx={{ transition: "background-color 0.15s ease" }}>
                        <TableCell sx={{ fontWeight: 700 }}>{user.id}</TableCell>
                        <TableCell sx={{ fontWeight: 700 }}>{user.fullName}</TableCell>
                        <TableCell>{user.email}</TableCell>
                        <TableCell>
                          <Chip
                            label={user.role}
                            color={user.role === "ADMIN" ? "secondary" : "primary"}
                            size="small"
                            variant="outlined"
                            sx={{ fontWeight: 700 }}
                          />
                        </TableCell>
                        <TableCell align="center">
                          <IconButton
                            color="info"
                            onClick={() => handleOpenView(user)}
                            title="View User Details"
                          >
                            <VisibilityIcon />
                          </IconButton>
                          <IconButton
                            color="error"
                            onClick={() => handleOpenDelete(user)}
                            title="Delete User Account"
                          >
                            <DeleteIcon />
                          </IconButton>
                        </TableCell>
                      </TableRow>
                    ))
                  )}
                </TableBody>
              </Table>
            </TableContainer>
          </CardContent>
        </Card>
      )}

      {/* VIEW DETAILS DIALOG */}
      <Dialog open={viewDialogOpen} onClose={() => setViewDialogOpen(false)} maxWidth="xs" fullWidth PaperProps={{ sx: { borderRadius: 3, border: "1px solid", borderColor: "divider" } }}>
        <DialogTitle fontWeight="800" sx={{ p: 3, pb: 1 }}>User Account Details</DialogTitle>
        <DialogContent dividers sx={{ p: 3 }}>
          {selectedUser && (
            <Box sx={{ display: "flex", flexDirection: "column", gap: 2 }}>
              <Typography variant="body2" color="text.secondary">
                <strong>ID:</strong> {selectedUser.id}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                <strong>Full Name:</strong> {selectedUser.fullName}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                <strong>Email Address:</strong> {selectedUser.email}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                <strong>System Role:</strong> {selectedUser.role}
              </Typography>
              <Typography variant="caption" color="success.main" fontWeight="700">
                ✔ Password Hashing Active (BCrypt Standard)
              </Typography>
            </Box>
          )}
        </DialogContent>
        <DialogActions sx={{ p: 2.5, bgcolor: "background.subtle" }}>
          <Button onClick={() => setViewDialogOpen(false)}>Close</Button>
        </DialogActions>
      </Dialog>

      {/* DELETE CONFIRMATION DIALOG */}
      <Dialog open={deleteDialogOpen} onClose={() => setDeleteDialogOpen(false)} PaperProps={{ sx: { borderRadius: 3, border: "1px solid", borderColor: "divider" } }}>
        <DialogTitle color="error" fontWeight="800">Confirm User Deletion</DialogTitle>
        <DialogContent>
          <DialogContentText>
            Are you sure you want to delete user account for <strong>{selectedUser?.fullName}</strong> ({selectedUser?.email})? This action cannot be undone.
          </DialogContentText>
        </DialogContent>
        <DialogActions sx={{ p: 2.5, bgcolor: "background.subtle" }}>
          <Button onClick={() => setDeleteDialogOpen(false)} disabled={deleting}>
            Cancel
          </Button>
          <Button
            variant="contained"
            color="error"
            onClick={handleDeleteUser}
            disabled={deleting}
            sx={{ borderRadius: 2, fontWeight: 700, px: 3 }}
          >
            {deleting ? "Deleting..." : "Delete User"}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}

export default UserManagement;