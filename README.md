# MedIntel AI – Personalized Medication Safety Assistant

**MedIntel AI** is a personalized medication safety assistant built to empower users with drug search, side effect information, drug-drug interaction checking, and Google Gemini AI-powered medication explanations—all presented through a clean, professional healthcare interface.

---

## Architecture Overview

```
                            MEDINTEL AI
                                 |
                                 ▼
                          React Frontend
                            Port 5173
                                 |
                                 ▼
                          Spring Boot API
                            Port 8081
                                 |
                                 ▼
                          FastAPI AI Service
                            Port 8000
                                 |
                                 ▼
                           Google Gemini
                              API

                            PostgreSQL
                               ▲
                               |
                          Spring Boot
```

- **Frontend**: React (Vite), Material UI (MUI), Axios, React Router, Redux.
- **Backend API**: Java 21, Spring Boot 4.x, Spring Security, JWT Authentication, BCrypt, JPA/Hibernate.
- **AI Integration**: Python FastAPI Service communicating with Google Gemini AI (`google-genai` SDK / REST API).
- **Database**: PostgreSQL 17 (`medintel_db` on port 5432).

---

## Primary Features

1. **User Authentication & Authorization**:
   - JWT-based authentication with BCrypt password hashing.
   - Separate access controls for **USER** and **ADMIN** roles.
   - Swagger authorization via Bearer Token.

2. **Medication Search & Details**:
   - Comprehensive medication database search.
   - Full medication overview, generic names, category, standard dosage, side effects, and precautions.
   - Clear distinction between verified database content and AI-generated information.

3. **Drug-Drug Interaction Checker**:
   - Evaluate potential contraindications between two medications.
   - Structured severity rating (High, Moderate, Low), mechanism description, and precautions.
   - Option to generate simplified patient explanations via Gemini AI.

4. **Gemini AI Assistant**:
   - Interactive safety consultant powered by Google Gemini (`gemini-3.8-flash`).
   - Strict medical prompts focused on patient education, safety warnings, and disclaimers.

5. **Admin Control Center**:
   - Real-time system monitoring dashboard (Total Users, Total Drugs, Total Interactions, AI Service Status, Database Status).
   - User Management: view user list, inspect details, delete users with confirmation.
   - Drug Management: full CRUD operations for adding, updating, and deleting medication records.

6. **User Profile & Security**:
   - View account profile details and assigned role.
   - Update user profile information.
   - Change password securely with BCrypt validation.

---

## Ports & Endpoints

| Service | Port | Base URL / Document |
| :--- | :--- | :--- |
| **React Frontend** | `5173` | `http://localhost:5173` |
| **Spring Boot Backend** | `8081` | `http://localhost:8081` |
| **Swagger UI** | `8081` | `http://localhost:8081/swagger-ui/index.html` |
| **FastAPI AI Service** | `8000` | `http://localhost:8000` |
| **AI Health Check** | `8000` | `http://localhost:8000/health` |
| **PostgreSQL Database** | `5432` | `jdbc:postgresql://localhost:5432/medintel_db` |

---

## Setup & Environment Variables

### 1. Database Setup (PostgreSQL 17)
Create the database in PostgreSQL:
```sql
CREATE DATABASE medintel_db;
```

### 2. AI Service Environment (`ai-service/.env`)
Create `ai-service/.env` (see `ai-service/.env.example`):
```env
GEMINI_API_KEY=YOUR_ACTUAL_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.8-flash
```

### 3. Backend Environment (`backend/.env`)
Create `backend/.env` (see `backend/.env.example`):
```env
SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/medintel_db
SPRING_DATASOURCE_USERNAME=postgres
SPRING_DATASOURCE_PASSWORD=YOUR_POSTGRES_PASSWORD
JWT_SECRET=YOUR_32_CHAR_OR_LONGER_RANDOM_JWT_SECRET
MEDINTEL_INITIAL_ADMIN_EMAIL=admin@example.com
MEDINTEL_INITIAL_ADMIN_PASSWORD=YOUR_STRONG_ADMIN_PASSWORD
```

### 4. Frontend Environment (`frontend/.env`)
Create `frontend/.env` (see `frontend/.env.example`):
```env
VITE_API_URL=http://localhost:8081
```

---

## Execution & Startup Order

### Step 1: Start PostgreSQL
Ensure PostgreSQL is running on `localhost:5432` with database `medintel_db`.

### Step 2: Start Python FastAPI AI Service
```bash
cd ai-service
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```
Verify health check at: `http://localhost:8000/health`

### Step 3: Start Spring Boot Backend
```bash
cd backend
mvnw.cmd spring-boot:run
```
Backend will start on: `http://localhost:8081`
Swagger UI: `http://localhost:8081/swagger-ui/index.html`

### Step 4: Start React Frontend
```bash
cd frontend
npm install
npm run dev
```
Frontend will be available at: `http://localhost:5173`

---

## Initial Administrator Provisioning

For fresh databases with no existing `ADMIN` account, set `MEDINTEL_INITIAL_ADMIN_EMAIL` and `MEDINTEL_INITIAL_ADMIN_PASSWORD` in your environment (or `backend/.env`) before starting the Spring Boot backend. Do not commit credentials to version control.

---

## API Summary

- `POST /api/auth/register` - User Registration
- `POST /api/auth/login` - User Login (returns JWT)
- `GET /api/drugs` - List all medications
- `GET /api/drugs/search?name=...` - Search medications
- `GET /api/drugs/{id}/explain` - Generate Gemini AI explanation
- `POST /api/interactions/check` - Check drug-drug interaction
- `POST /api/ai/ask` - Consult Gemini AI Assistant
- `GET /api/admin/stats` - Admin system monitoring metrics
- `GET /api/admin/users` - Admin user management
- `GET /api/admin/drugs` - Admin drug management CRUD
- `POST /api/users/change-password` - Secure password update

---

## Security & Medical Compliance Notice

- Gemini API keys are maintained strictly server-side within the Python FastAPI service and are never exposed in frontend bundles.
- Password hashes use BCrypt encryption; plain text passwords are never stored or logged.
- Admin APIs require valid JWTs containing `ROLE_ADMIN`.
- All AI responses feature educational disclaimers emphasizing that AI outputs do not substitute professional medical advice.
