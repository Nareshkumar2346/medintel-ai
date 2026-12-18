# MedIntel AI — Project Master Reference & Documentation Index

## 1. Executive Master Index

Welcome to the definitive technical reference and architecture documentation suite for **MedIntel AI** (Personalized Medication Safety Assistant).

All architectural audits, clinical evaluations, database schemas, and API references are cataloged below. Click any document to open its exhaustive technical specification.

```mermaid
graph TD
    Master["PROJECT_MASTER_REFERENCE.md<br/>(Central Documentation Index)"]

    subgraph SystemOverview ["Foundations & System Architecture"]
        DOC1["1. PROJECT_OVERVIEW.md<br/>Problem, Personas, Verified Scope"]
        DOC2["2. ARCHITECTURE.md<br/>Topology, Sequence Flows, Resilience"]
        DOC3["3. TECHNICAL_STACK.md<br/>Dependencies, Versions, Configurations"]
    end

    subgraph ImplementationAudits ["Module Audits & References"]
        DOC4["4. FRONTEND_AUDIT.md<br/>19 Routes, MUI Design System, Mocks"]
        DOC5["5. BACKEND_API_REFERENCE.md<br/>Spring Boot Endpoints, Security, DTOs"]
        DOC6["6. DATABASE_REFERENCE.md<br/>17 Tables, 30k DDIs, PostgreSQL ERD"]
        DOC7["7. AI_MODEL_AND_SAFETY.md<br/>Qwen2.5-3B GGUF, ChatML, Guardrails"]
    end

    subgraph AssuranceStrategy ["Assurance, Safety & Strategy"]
        DOC8["8. DATA_PROVENANCE_AND_QUALITY.md<br/>DailyMed DDI Math, openFDA, ETL"]
        DOC9["9. SECURITY_AND_PRIVACY_AUDIT.md<br/>JWT, BCrypt, Air-Gap HIPAA, Injections"]
        DOC10["10. TEST_AND_RUNTIME_REPORT.md<br/>20/20 PASS, Benchmarks, Service Health"]
        DOC11["11. DIFFERENTIATOR_GAP_ANALYSIS.md<br/>3 Clinical Differentiators vs Reality"]
        DOC12["12. HACKATHON_READINESS.md<br/>Judging Checklist, 3-Min Demo Script, P0-P3"]
    end

    Master --> SystemOverview
    Master --> ImplementationAudits
    Master --> AssuranceStrategy
```

---

## 2. Documentation Suite Navigation

| Document | Primary Focus | Key Highlights |
| :--- | :--- | :--- |
| **[PROJECT_OVERVIEW.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/PROJECT_OVERVIEW.md)** | System Purpose & Scope | Clinical problem statement, target personas, documented vs. verified implementation breakdown. |
| **[ARCHITECTURE.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/ARCHITECTURE.md)** | System Topology & Flows | Microservice topology, sequence diagrams, inter-service REST protocols, circuit breaking. |
| **[TECHNICAL_STACK.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/TECHNICAL_STACK.md)** | Tech Inventory & Config | Exact library versions (React 19, Spring 4.1, Qwen2.5-3B, PG 17), hardware specs. |
| **[FRONTEND_AUDIT.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/FRONTEND_AUDIT.md)** | UI/UX & Route Analysis | Audit of 19 routes, Redux Toolkit, design tokens, real API connections vs mock pages. |
| **[BACKEND_API_REFERENCE.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/BACKEND_API_REFERENCE.md)** | Core REST API Manual | Spring Boot controller endpoints, request/response DTO schemas, security filters. |
| **[DATABASE_REFERENCE.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/DATABASE_REFERENCE.md)** | Schema & Entity Manual | 17 PostgreSQL tables, indexes, row counts (3,346 drugs, 29,939 DDIs), ER diagram. |
| **[AI_MODEL_AND_SAFETY.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/AI_MODEL_AND_SAFETY.md)** | AI Guardrails & Grounding | Qwen2.5-3B Q4_K_M GGUF, CPU inference, ChatML formatting, anti-hallucination engine. |
| **[DATA_PROVENANCE_AND_QUALITY.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/DATA_PROVENANCE_AND_QUALITY.md)** | Clinical Data Forensic | Mathematical reconciliation (36,889 raw $\to$ 29,939 unique pairs), deduplication rules. |
| **[SECURITY_AND_PRIVACY_AUDIT.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/SECURITY_AND_PRIVACY_AUDIT.md)** | Cryptography & Privacy | BCrypt, JWT tokens, air-gapped HIPAA advantage, prompt injection defense. |
| **[TEST_AND_RUNTIME_REPORT.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/TEST_AND_RUNTIME_REPORT.md)** | Quality Assurance & Health | 20/20 automated tests PASS, sub-10ms lookup benchmarks, build status. |
| **[DIFFERENTIATOR_GAP_ANALYSIS.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/DIFFERENTIATOR_GAP_ANALYSIS.md)** | Clinical Innovation Review | Analysis of the 3 signature features: Evidence Reports, Safety Tracker, Unknown Risks. |
| **[HACKATHON_READINESS.md](file:///c:/Naresh/PERSONAL/WORK/MedIntel/docs/HACKATHON_READINESS.md)** | Pitch & Execution Plan | 3-minute hackathon demo script, judging rubric alignment, P0–P3 roadmap. |

---

## 3. Quick Start & Execution Guide

### 3.1 Prerequisites
- **Java**: JDK 21+ (`java -version`)
- **Python**: Python 3.12+ 64-bit (`python --version`)
- **Node.js**: Node v20+ / NPM v10+ (`node -v`)
- **Database**: PostgreSQL 17 running on port `5432` (`medintel_db`)

---

### 3.2 Service Startup Commands

Run each command in a separate terminal:

#### Terminal 1: PostgreSQL 17 (Host Port 5432)
Ensure PostgreSQL service is running:
```powershell
Get-Service -Name postgresql*
```

#### Terminal 2: Core Backend (Spring Boot 8081)
```powershell
cd c:\Naresh\PERSONAL\WORK\MedIntel\backend
.\mvnw spring-boot:run
```
*Health check*: `http://localhost:8081/api/health`
*Swagger UI*: `http://localhost:8081/swagger-ui.html`

#### Terminal 3: AI Inference Engine (FastAPI 8000)
```powershell
cd c:\Naresh\PERSONAL\WORK\MedIntel\ai-service
# Activate virtual environment if configured, then start:
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```
*Health check*: `http://localhost:8000/health`
*FastAPI Docs*: `http://localhost:8000/docs`

#### Terminal 4: Frontend Client (Vite 5173)
```powershell
cd c:\Naresh\PERSONAL\WORK\MedIntel\frontend
npm run dev
```
*Application URL*: `http://localhost:5173`

---

## 4. Key Performance Baseline Summary

| Metric | Measured Baseline |
| :--- | :--- |
| **Master Drugs in PostgreSQL** | **3,346** |
| **Verified Drug-Drug Interactions** | **29,939** |
| **FDA Boxed Warnings** | **56** |
| **FDA Contraindications** | **88** |
| **Symmetric Interaction Query Latency** | **7.71 ms** (Average across 50 runs) |
| **Regression Test Pass Rate** | **20 / 20 (100% PASS)** |
| **AI Inference Mode** | **Offline Local CPU (Zero cloud leakage)** |
| **AI Model Binary** | **Qwen2.5-3B-Instruct (Q4_K_M GGUF, 2.05 GB)** |
| **Backend Build Status** | **BUILD SUCCESS (0 compilation errors)** |
| **Frontend Build Status** | **PASS (158 modules built in 12.7s)** |
