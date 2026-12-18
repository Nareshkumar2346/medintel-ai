# MedIntel AI — Project Overview & Executive Summary

## 1. Executive Summary

**MedIntel AI** (Personalized Medication Safety Assistant) is a clinical decision support and patient-facing medication safety application designed to address adverse drug events (ADEs), drug-drug interactions (DDIs), and medication misinformation.

In clinical pharmacology and everyday patient care, medication errors and unflagged drug interactions represent one of the leading causes of preventable hospitalizations worldwide. Generic public web searches frequently provide ambiguous, hallucinated, or uncontextualized advice, while professional clinical tools (e.g., Lexicomp, Micromedex, Epocrates) are gated behind enterprise paywalls, complex pay-per-seat subscriptions, or clinical jargon inaccessible to patients.

MedIntel AI combines:
1. An authoritative **PostgreSQL 17** relational database populated with **3,346 master drug entities**, **29,939 verified drug-drug interactions**, **56 FDA boxed warnings**, and **88 contraindications**.
2. A high-performance **Java 21 Spring Boot 4.x** core backend implementing sub-10ms symmetric interaction lookups, pharmacologically grounded stereochemical relationship recognition, and role-based access control.
3. A local, offline-capable **Qwen2.5-3B-Instruct (Q4_K_M GGUF)** AI inference service running via `llama-cpp-python` on CPU with strict prompt-level grounding on database records to prevent hallucination.
4. A modern, responsive **React 19 / MUI** healthcare application featuring unified dark/light themes, accessible medication cabinets, clinical risk badges, and interactive interaction visualization.

---

## 2. Core Problem Statement

### 2.1 The Clinical Challenge
- **Polypharmacy Epidemic**: Patients with multi-morbidity regularly take 5 or more concurrent prescription medications, vastly multiplying the potential combinations of adverse biochemical interactions.
- **Enantiomer & Stereoisomer Blindness**: Generic tools often treat active optical isomers (such as *(S)-Warfarin* vs *(R)-Warfarin*) as unrelated drugs or completely separate compounds, failing to alert patients to stereochemical redundancy or cross-reactivity.
- **AI Hallucinations in Healthcare**: Commercial General-Purpose LLMs frequently hallucinate drug interactions that do not exist, or miss life-threatening contraindications because they generate text probabilistically rather than retrieving vetted clinical evidence.
- **Information Asymmetry**: Complex FDA drug package inserts and pharmacokinetics terminology (CYP450 enzyme inhibition, QT prolongation, pharmacodynamics antagonism) are incomprehensible to average patients.

### 2.2 MedIntel AI Solution Architecture
MedIntel AI enforces a **Strict Database-First Grounding Pattern**:
- Every interaction query is first resolved by querying indexed PostgreSQL tables.
- If an interaction is verified, its exact clinical description, severity tier (`High/Severe`, `Moderate`, `Low/Minor`), mechanism, and precautions are retrieved from the database.
- The AI service does **not** invent medical facts; it acts as an **educational translator**, converting the verified database record into clear, patient-friendly guidance with mandatory disclaimers.
- If no verified record exists, the system refuses to guess, explicitly communicating that no documented interaction exists in the verified database and recommending pharmacist consultation.

---

## 3. Target User Personas

| Persona | Primary Goal | Key Features Leveraged |
| :--- | :--- | :--- |
| **Active Patient / Caregiver** | Validate safety of daily medications and understand risk profiles in plain English. | `InteractionChecker`, `MyCabinet`, `DrugSearch`, `AIChat`, `SafetyCenter` |
| **Pharmacist / Clinician** | Rapidly look up verified drug-drug interaction pairs, contraindications, and FDA boxed warnings. | Indexed bidirectional search, stereochemical checks, FDA boxed warning badges |
| **Healthcare Administrator** | Manage drug database entries, monitor system health, inspect audit logs, and oversee user activity. | `AdminDashboard`, `DrugManagement`, `UserManagement`, `AIMonitoring`, `SystemHealth` |

---

## 4. Current State: Documented Scope vs. Verified Reality

To maintain strict engineering rigor, this audit delineates what is **fully implemented and verified**, what is **partially implemented**, and what exists only as **client-side mocks or planned schemas**.

```mermaid
pie title Implementation Status Breakdown
    "Fully Functional & Verified" : 78
    "Partially Implemented / Unconnected Schema" : 14
    "Client-Side Mock Only" : 8
```

### 4.1 Fully Functional & Verified Implementations
1. **Drug Master Catalog**: 3,346 master drug entities in PostgreSQL with search by generic name, brand name, and drug class.
2. **Drug-Drug Interaction Engine**: 29,939 unique directional pairs loaded and queried bidirectionally with index-assisted response times under 10ms.
3. **Stereochemical Relationship Engine**: Automatic identification of parent-enantiomer pairs (e.g., Warfarin vs (R)-warfarin) returning warning status `STEREOCHEMICAL_RELATIONSHIP`.
4. **FDA Safety Annotations**: 56 Boxed Warnings and 88 Contraindications retrieved and rendered on drug detail cards.
5. **Local Qwen AI Grounding**: FastAPI service hosting `Qwen2.5-3B-Instruct-Q4_K_M.gguf` on CPU. Spring Boot extracts verified PostgreSQL context and injects it into ChatML prompts.
6. **Authentication & Authorization**: JWT token generation, BCrypt password hashing, Spring Security filter chain, and Role-Based Access Control (`ROLE_USER`, `ROLE_ADMIN`).
7. **Frontend Design System**: Consistent Material UI 9 theme across 19 views with responsive layout, dark/light modes, and unified typography.
8. **Automated Test Suites**: 14/14 Phase 2/3 regression tests and 6/6 interaction checker tests passing with 100% success.

### 4.2 Partially Implemented / Schema Mismatch Gaps
1. **Interaction History Persistence**:
   - *Database*: Tables `interaction_checks` (6 columns) and `interaction_check_items` (9 columns) exist in PostgreSQL schema `V2__database_upgrade.sql`.
   - *Current State*: Tables contain **0 rows**. Spring Boot `DrugInteractionService` does not execute an `INSERT` into `interaction_checks` during `/api/interactions/check`.
   - *Frontend Impact*: `History.jsx` currently displays hardcoded mock history items (`Paracetamol 500mg`, `Aspirin ⚡ Warfarin`).
2. **AI Conversation Persistence**:
   - *Database*: Tables `ai_conversations`, `ai_messages`, and `ai_message_evidence` exist in PostgreSQL.
   - *Current State*: Tables contain **0 rows**. Chat history is stored only in an in-memory Python dictionary in `ai-service/services/chat_service.py` (`conversation_histories = {}`).

### 4.3 Planned / Client-Side Mock Views
1. **Safety Center Metrics**: `SafetyCenter.jsx` renders informative safety guidelines and FDA recall summaries, but utilizes mock card lists rather than a live OpenFDA RSS feed.
2. **AI Monitoring Metrics**: `AIMonitoring.jsx` in the Admin panel renders system resource dials and latency graphs; while CPU/memory stats can be queried from FastAPI `/health`, historical latency aggregation is simulated on the client.

---

## 5. Architectural Directory Layout

The MedIntel AI repository is organized as a unified monorepo:

```
c:/Naresh/PERSONAL/WORK/MedIntel/
├── backend/                       # Java 21 / Spring Boot 4.1.0 Core Backend
│   ├── src/main/java/com/medintel/backend/
│   │   ├── config/                # SecurityConfig, OpenAPIConfig, RestTemplateConfig
│   │   ├── controller/            # REST Controllers (Drug, Interaction, Auth, AI, Admin)
│   │   ├── dto/                   # Data Transfer Objects
│   │   ├── entity/                # JPA Hibernate Entities
│   │   ├── filter/                # JwtAuthenticationFilter
│   │   ├── repository/            # Spring Data JPA Repositories
│   │   └── service/               # Business Logic & Database Grounding
│   ├── src/main/resources/
│   │   ├── application.properties # Server port, JDBC URL, JWT secret
│   │   └── db/migration/          # Flyway SQL migrations (V1, V2)
│   └── pom.xml                    # Maven build manifest
├── frontend/                      # React 19 / Vite 7 / Material UI SPA
│   ├── src/
│   │   ├── components/            # AppShell, TopHeader, Sidebar, Modals
│   │   ├── pages/                 # 19 Screen Views (Admin, User, Auth, Common)
│   │   ├── redux/                 # Redux Toolkit store and authSlice
│   │   ├── routes/                # AppRoutes, ProtectedRoute, AdminRoute
│   │   ├── services/              # Axios API service clients
│   │   └── theme/                 # Dark/Light theme design tokens
│   ├── package.json               # NPM dependency manifest
│   └── vite.config.js             # Vite build configuration
├── ai-service/                    # Python 3.12 / FastAPI AI Inference Service
│   ├── core/                      # Settings, model loaders, Llama-cpp wrappers
│   ├── models/local/              # Qwen2.5-3B-Instruct-Q4_K_M.gguf binary
│   ├── routes/                    # FastAPI endpoints (/chat, /predict, /drug/explain)
│   ├── services/                  # Prompt engineering, ChatML formatting, local provider
│   └── requirements.txt           # Python dependencies (llama-cpp-python, torch, etc.)
├── database/                      # SQL initializers, dataset scrapers, and raw corpora
└── docs/                          # Comprehensive technical documentation & audits
```

---

## 6. Key Project Metrics Summary

| Dimension | Measured Metric | Evidence / Source |
| :--- | :--- | :--- |
| **Master Drug Records** | **3,346** | `SELECT COUNT(*) FROM drugs;` |
| **Drug-Drug Interactions** | **29,939** | `SELECT COUNT(*) FROM drug_interactions;` |
| **Drug Identifiers (RxNorm, NDC)** | **3,914** | `SELECT COUNT(*) FROM drug_identifiers;` |
| **FDA Boxed Warnings** | **56** | `SELECT COUNT(*) FROM drug_warnings;` |
| **FDA Contraindications** | **88** | `SELECT COUNT(*) FROM drug_contraindications;` |
| **Interaction Lookup Latency** | **7.71 ms** | Average across 50 bidirectional queries |
| **Regression Test Pass Rate** | **100% (20/20)** | `phase23_regression_test.py` (14/14) + `test_interaction_checker.py` (6/6) |
| **Backend Build Status** | **SUCCESS** | `mvn test-compile` (0 errors) |
| **Frontend Build Status** | **SUCCESS** | `npm run build` (0 errors, Vite bundle: 12.7s) |
