# MedIntel AI — Frontend Architecture & UI/UX Audit

## 1. Frontend Structure & Architecture

The MedIntel AI frontend is built with **React 19** and **Vite 7**, leveraging **Material UI (MUI 9)** as its core design system. The application enforces a clinical, accessible visual aesthetic with unified dark/light themes, card containers, risk badges, responsive layouts, and centralized API services.

```mermaid
graph TD
    App["App.jsx<br/>(Redux Provider + ThemeProvider)"]
    AppRoutes["AppRoutes.jsx<br/>(BrowserRouter)"]

    App --> AppRoutes

    AppRoutes --> AuthLayout["AuthLayout.jsx<br/>(Full-page cards)"]
    AuthLayout --> Login["/login (Login.jsx)"]
    AuthLayout --> Register["/register (Register.jsx)"]

    AppRoutes --> Home["/ (Home.jsx - Landing Page)"]

    AppRoutes --> MainLayout["MainLayout.jsx<br/>(AppShell + Sidebar + TopHeader)"]

    MainLayout --> ProtectedRoute["ProtectedRoute.jsx (User Guard)"]
    MainLayout --> AdminRoute["AdminRoute.jsx (ROLE_ADMIN Guard)"]

    ProtectedRoute --> Dashboard["/dashboard (Dashboard.jsx)"]
    ProtectedRoute --> DrugSearch["/drugs (DrugSearch.jsx)"]
    ProtectedRoute --> InteractionChecker["/interactions (InteractionChecker.jsx)"]
    ProtectedRoute --> AIAnalysis["/ai (AIAnalysis.jsx)"]
    ProtectedRoute --> AIChat["/chat & /assistant (AIChat.jsx)"]
    ProtectedRoute --> MyCabinet["/cabinet (MyCabinet.jsx)"]
    ProtectedRoute --> SafetyCenter["/safety (SafetyCenter.jsx)"]
    ProtectedRoute --> History["/history (History.jsx)"]
    ProtectedRoute --> Profile["/profile (Profile.jsx)"]

    AdminRoute --> AdminDashboard["/admin (AdminDashboard.jsx)"]
    AdminRoute --> UserManagement["/admin/users (UserManagement.jsx)"]
    AdminRoute --> DrugManagement["/admin/drugs (DrugManagement.jsx)"]
    AdminRoute --> AIMonitoring["/admin/ai (AIMonitoring.jsx)"]
    AdminRoute --> SystemHealth["/admin/system (SystemHealth.jsx)"]
    AdminRoute --> AuditLogs["/admin/audit (AuditLogs.jsx)"]
```

---

## 2. Complete Route Inventory (19 Routes)

| Path | Component | Guard / Access | Real API Connection | Current Data Source |
| :--- | :--- | :--- | :--- | :--- |
| `/` | `Home.jsx` | Public | None (Static) | Static promotional hero and clinical features |
| `/login` | `Login.jsx` | Public (AuthLayout) | `POST /api/auth/login` | Real Spring Boot Auth API |
| `/register` | `Register.jsx` | Public (AuthLayout) | `POST /api/auth/register` | Real Spring Boot Auth API |
| `/dashboard` | `Dashboard.jsx` | `ProtectedRoute` | `GET /api/drugs`, `GET /api/user/medications` | Real Backend APIs |
| `/drugs` | `DrugSearch.jsx` | `ProtectedRoute` | `GET /api/drugs/search`, `GET /api/drugs/{id}` | Real Backend APIs |
| `/interactions` | `InteractionChecker.jsx` | `ProtectedRoute` | `GET /api/interactions/check`, `POST /api/ai/interaction` | Real Backend + Grounded AI |
| `/ai` | `AIAnalysis.jsx` | `ProtectedRoute` | `POST /api/ai/analyze` | Real Backend AI bridge |
| `/chat` | `AIChat.jsx` | `ProtectedRoute` | `POST /api/ai/chat`, `POST /api/ai/chat/reset` | Real Grounded Qwen AI |
| `/assistant` | `AIChat.jsx` | `ProtectedRoute` | `POST /api/ai/chat` | Real Grounded Qwen AI (Alias) |
| `/cabinet` | `MyCabinet.jsx` | `ProtectedRoute` | `GET/POST/DELETE /api/user/medications` | Real Backend Database API |
| `/safety` | `SafetyCenter.jsx` | `ProtectedRoute` | None | **Client-side mock data** (FDA recall cards) |
| `/history` | `History.jsx` | `ProtectedRoute` | None | **Client-side mock data** (`Paracetamol`, `Warfarin`) |
| `/profile` | `Profile.jsx` | `ProtectedRoute` | `GET /api/users/profile`, `PUT /api/users/profile` | Real Backend User API |
| `/admin` | `AdminDashboard.jsx` | `AdminRoute` | `GET /api/admin/stats` | Real Backend Admin Stats |
| `/admin/users` | `UserManagement.jsx` | `AdminRoute` | `GET/PUT/DELETE /api/admin/users` | Real Backend Admin API |
| `/admin/drugs` | `DrugManagement.jsx` | `AdminRoute` | `GET/POST/PUT/DELETE /api/drugs` | Real Backend Admin API |
| `/admin/ai` | `AIMonitoring.jsx` | `AdminRoute` | `GET /api/health/ai` | Real Health status + Client telemetry simulation |
| `/admin/system`| `SystemHealth.jsx` | `AdminRoute` | `GET /api/health` | Real Backend Health Check |
| `/admin/audit` | `AuditLogs.jsx` | `AdminRoute` | `GET /api/admin/audit-logs` | Real Backend Audit Logs Table |

---

## 3. UI/UX Consolidation Reference Standard

In Phase 3 of the project, four foundational pages were established as the definitive **MedIntel Design System Reference**:
1. **Profile Page (`Profile.jsx`)**: Card surfaces, avatar badge, two-column layout, structured medical details.
2. **Drug Search Page (`DrugSearch.jsx`)**: Search hero bar, real-time query debounce, structured medication chips (RxNorm, ATC, Class), drawer/modal view for drug details.
3. **Interaction Checker Page (`InteractionChecker.jsx`)**: Dual medication selector with swap button, clinical risk color banner (`High/Severe` in crimson, `Moderate` in amber, `Low` in info-cyan), pharmacological mechanism breakdown, stereochemical warning banner.
4. **AI Assistant (`AIChat.jsx`)**: Multi-turn conversation bubble hierarchy, grounded database evidence pill badges, clear conversation button, instant disclaimer footer.

All other 15 views in the application were subsequently harmonized to adopt this exact visual language:
- **Border Radii**: Uniform `borderRadius: 3` (12px) on cards and `borderRadius: 2` (8px) on chips and buttons.
- **Elevation**: Flat bordered papers (`variant="outlined"`) with subtle hover transitions (`transform: translateY(-2px)`).
- **Dark/Light Mode**: Full CSS token switching using MUI palette variables (`mode === 'dark' ? '#0f172a' : '#f8fafc'`).

---

## 4. Frontend State Management & API Architecture

### 4.1 Redux Toolkit (`redux/store.js` & `redux/slices/authSlice.js`)
- Manages authentication state: `token`, `user`, `role`, `isAuthenticated`, `loading`, `error`.
- Persists user session in `localStorage` (`token` and `user` JSON).
- Automatically clears session state upon 401 Unauthorized interceptor responses.

### 4.2 Centralized API Client (`services/api.js`)
- Standard Axios instance pointing to `http://localhost:8081/api`.
- Request Interceptor: Automatically inspects Redux state or `localStorage` and appends `Authorization: Bearer <token>` to all outgoing requests.
- Response Interceptor: Standardizes error extraction, catching backend `GlobalExceptionHandler` error messages (`error.response.data.message`).

### 4.3 Service Inventory (`services/`)
- `authService.js`: `login()`, `register()`, `logout()`, `getCurrentUser()`
- `drugService.js`: `getAllDrugs()`, `searchDrugs()`, `getDrugById()`, `getDrugWarnings()`, `getDrugContraindications()`
- `interactionService.js`: `checkDrugInteraction()`, `explainDrugInteraction()`
- `aiService.js`: `sendChatMessage()`, `resetChatSession()`, `analyzeGeneralQuery()`
- `cabinetService.js`: `getUserMedications()`, `addMedication()`, `removeMedication()`
- `userService.js`: `getUserProfile()`, `updateUserProfile()`, `changePassword()`
- `adminService.js`: `getAdminStats()`, `getAllUsers()`, `updateUserRole()`, `deleteUser()`
- `adminDrugService.js`: `createDrug()`, `updateDrug()`, `deleteDrug()`
- `auditService.js`: `getAuditLogs()`

---

## 5. Critical Frontend Gaps & Mock Data Audits

1. **History View (`History.jsx`)**:
   - *Current Implementation*: Displays a hardcoded list of two sample interaction checks:
     - `Paracetamol 500mg` (Single drug review, Low Risk)
     - `Aspirin + Warfarin` (Pair check, High Risk)
   - *Root Cause*: Backend endpoints `/api/interactions/history` are not yet wired to PostgreSQL tables `interaction_checks` and `interaction_check_items`.
   - *Fix Needed*: Implement `GET /api/interactions/history` in `DrugInteractionController.java` and connect `History.jsx` via `interactionService.getInteractionHistory()`.

2. **Safety Center (`SafetyCenter.jsx`)**:
   - *Current Implementation*: Renders static educational cards covering medication storage, expiration dates, and FDA recall notices.
   - *Status*: Highly polished UI, but purely educational and static.

3. **Accessibility (a11y) Audit**:
   - High color contrast ratio: Dark theme text (`#f8fafc`) on dark backgrounds (`#0f172a`) exceeds WCAG AAA (13.5:1).
   - Form inputs include labels and placeholder text.
   - Screen reader announcements (`aria-live="polite"`) should be added to the AI streaming response container.
