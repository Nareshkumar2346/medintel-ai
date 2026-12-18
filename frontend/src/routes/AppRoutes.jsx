import {
  BrowserRouter,
  Routes,
  Route,
} from "react-router-dom";

import MainLayout from "../layouts/MainLayout";
import AuthLayout from "../layouts/AuthLayout";

import Register from "../pages/auth/Register";
import Home from "../pages/common/Home";
import Login from "../pages/auth/Login";

import Dashboard from "../pages/dashboard/Dashboard";
import DrugSearch from "../pages/drugs/DrugSearch";
import InteractionChecker from "../pages/interactions/InteractionChecker";
import AIAnalysis from "../pages/ai/AIAnalysis";
import AIChat from "../pages/ai/AIChat";
import Profile from "../pages/user/Profile";
import MyCabinet from "../pages/user/MyCabinet";
import SafetyCenter from "../pages/common/SafetyCenter";
import History from "../pages/user/History";

import AdminDashboard from "../pages/admin/AdminDashboard";
import UserManagement from "../pages/admin/UserManagement";
import DrugManagement from "../pages/admin/DrugManagement";
import AIMonitoring from "../pages/admin/AIMonitoring";
import SystemHealth from "../pages/admin/SystemHealth";
import AuditLogs from "../pages/admin/AuditLogs";

import ProtectedRoute from "./ProtectedRoute";
import AdminRoute from "./AdminRoute";

function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>

        {/* PUBLIC STANDALONE LANDING PAGE (NO SIDEBAR, NO AUTHENTICATED HEADER) */}
        <Route path="/" element={<Home />} />

        {/* STANDALONE AUTHENTICATION ROUTES (NO SIDEBAR, NO TOP HEADER) */}
        <Route element={<AuthLayout />}>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
        </Route>

        {/* MAIN APPLICATION LAYOUT (WITH APPSHELL / SIDEBAR / TOP HEADER) */}
        <Route element={<MainLayout />}>

          {/* AUTHENTICATED USER ROUTES */}
          <Route element={<ProtectedRoute />}>
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/drugs" element={<DrugSearch />} />
            <Route path="/interactions" element={<InteractionChecker />} />
            <Route path="/ai" element={<AIAnalysis />} />
            <Route path="/chat" element={<AIChat />} />
            <Route path="/assistant" element={<AIChat />} />
            <Route path="/cabinet" element={<MyCabinet />} />
            <Route path="/safety" element={<SafetyCenter />} />
            <Route path="/history" element={<History />} />
            <Route path="/profile" element={<Profile />} />
          </Route>

          {/* ADMIN ROUTES */}
          <Route element={<AdminRoute />}>
            <Route path="/admin" element={<AdminDashboard />} />
            <Route path="/admin/users" element={<UserManagement />} />
            <Route path="/admin/drugs" element={<DrugManagement />} />
            <Route path="/admin/ai" element={<AIMonitoring />} />
            <Route path="/admin/system" element={<SystemHealth />} />
            <Route path="/admin/audit" element={<AuditLogs />} />
          </Route>

        </Route>

      </Routes>
    </BrowserRouter>
  );
}

export default AppRoutes;