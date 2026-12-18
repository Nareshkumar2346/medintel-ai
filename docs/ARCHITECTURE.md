# MedIntel AI — System Architecture & Component Topology

## 1. System Architecture Overview

MedIntel AI follows a decoupled, three-tier microservice architecture augmented with an offline-first local Artificial Intelligence inference engine. The design prioritizes **deterministic clinical safety**, ensuring that patient-facing guidance is firmly anchored to an authoritative relational database rather than probabilistic LLM hallucinations.

```mermaid
graph TB
    subgraph Client Layer ["Client Tier (Browser)"]
        SPA["React 19 / Vite SPA<br/>Port: 5173<br/>MUI Design System + Redux Toolkit"]
    end

    subgraph Core Backend Layer ["Core Application Tier (Java 21)"]
        Gateway["Spring Boot 4.1.0 Web Server<br/>Port: 8081"]
        Security["Spring Security Filter Chain<br/>JJWT 0.12.7 Authentication"]
        DDI_Engine["Drug & Interaction Engine<br/>Symmetric Bidirectional Matcher"]
        Grounding["AIService Context Extractor<br/>Grounding & Safety Guard"]
    end

    subgraph Data Layer ["Persistence Tier (PostgreSQL 17)"]
        DB[("PostgreSQL 17<br/>Port: 5432<br/>Database: medintel_db<br/>3,346 Drugs | 29,939 DDIs")]
    end

    subgraph AI Layer ["Inference Tier (Python 3.12)"]
        FastAPI["FastAPI 0.141.1 Server<br/>Port: 8000<br/>Uvicorn ASGI Engine"]
        LlamaCPP["llama-cpp-python Engine<br/>CPU Inference (6 Threads)"]
        Model[("Qwen2.5-3B-Instruct<br/>Q4_K_M GGUF (2.0 GB)")]
    end

    SPA -->|"HTTPS / JSON (Axios)<br/>Bearer JWT"| Gateway
    Gateway --> Security
    Security --> DDI_Engine
    Security --> Grounding
    DDI_Engine -->|"JDBC / HikariCP Pool<br/>Port: 5432"| DB
    Grounding -->|"JDBC / HikariCP Pool"| DB
    Grounding -->|"HTTP REST / JSON<br/>RestTemplate (Port: 8000)"| FastAPI
    FastAPI --> LlamaCPP
    LlamaCPP --> Model
```

---

## 2. Component Topology & Service Inventory

| Service Name | Technology / Version | Host / Port | Responsibility |
| :--- | :--- | :--- | :--- |
| **Frontend SPA** | React 19.1.1, Vite 7.1.2, Material UI 9.3.1, Redux Toolkit 2.12.0 | `localhost:5173` | Patient & Admin responsive interface, state management, form validation, interaction cards. |
| **Backend Core** | Java 21, Spring Boot 4.1.0, Hibernate 6.6, JJWT 0.12.7 | `localhost:8081` | Central business orchestrator, REST API, authentication, stereochemical evaluation, DDI retrieval, AI prompt grounding. |
| **AI Inference Service** | Python 3.12, FastAPI 0.141.1, Uvicorn 0.52.0, `llama-cpp-python` 0.3.35 | `localhost:8000` | Local GGUF language model inference, ChatML formatting, multi-turn history buffer. |
| **Primary Database** | PostgreSQL 17.0, HikariCP Connection Pool | `localhost:5432` (`medintel_db`) | Master drug entities, pairwise drug interactions, FDA warnings, contraindications, user credentials, audit logs. |

---

## 3. End-to-End Sequence Flows

### 3.1 Interaction Checker Evaluation Flow

The interaction checking pipeline ensures complete symmetry: querying `(Drug A, Drug B)` yields identical verified results to `(Drug B, Drug A)` with zero database duplication.

```mermaid
sequenceDiagram
    autonumber
    actor User as Patient / Clinician
    participant UI as React SPA (InteractionChecker)
    participant Core as Spring Boot Core (8081)
    participant DB as PostgreSQL 17 (5432)
    participant AI as FastAPI Service (8000)

    User->>UI: Selects Drug A ("Aspirin") & Drug B ("Warfarin")
    UI->>Core: GET /api/interactions/check?drug1=Aspirin&drug2=Warfarin
    Core->>DB: Query Drug A & Drug B entities
    DB-->>Core: Returns Drug entities with ATC codes & parents

    rect rgb(240, 248, 255)
        Note over Core: Stereochemical & Redundancy Check
        Core->>Core: Compare canonical_atc and parent_drug_name
    end

    Core->>DB: SELECT FROM drug_interactions WHERE (drug1=A AND drug2=B) OR (drug1=B AND drug2=A)
    DB-->>Core: Returns 1+ Interaction Records (Severity: Major, Mechanism: Bleeding Risk)
    Core-->>UI: 200 OK { statusState: "INTERACTION_FOUND", interaction: {...} }
    UI->>User: Displays Clinical Alert Card (High Risk / Red Chip)

    opt User Requests AI Plain-Language Explanation
        User->>UI: Clicks "Explain with AI"
        UI->>Core: POST /api/interactions/explain { drug1, drug2 }
        Core->>DB: Re-verify interaction record from DB
        DB-->>Core: Verified record
        Core->>AI: POST /api/ai/interaction { drug1, drug2, severity, interaction, recommendation }
        Note over AI: Strictly formats prompt with verified DB context
        AI->>AI: Local Qwen2.5-3B CPU Inference
        AI-->>Core: { success: true, explanation: "Combining Aspirin and Warfarin significantly increases..." }
        Core-->>UI: 200 OK (Plain text educational translation)
        UI->>User: Renders AI Medical Explanation Dialog
    end
```

---

### 3.2 AI Assistant / AIChat Grounding Flow

When a user interacts with the AI Assistant, the backend intercepts the natural language query, scans for all known drug mentions against the database catalog, extracts the clinical interaction evidence, and provides this context to the AI service.

```mermaid
sequenceDiagram
    autonumber
    actor User as User in AIChat
    participant UI as React AIChat View
    participant Core as Spring Boot Core (AIService)
    participant DB as PostgreSQL 17 (medintel_db)
    participant AI as FastAPI (Qwen2.5-3B)

    User->>UI: Submits query: "Can I take Ibuprofen with Lisinopril?"
    UI->>Core: POST /api/ai/chat { message: "Can I take Ibuprofen with Lisinopril?", conversation_id: "uuid-123" }

    rect rgb(245, 255, 250)
        Note over Core: Grounding & Entity Extraction
        Core->>DB: SELECT drug_name FROM drugs ORDER BY length DESC
        DB-->>Core: Returns drug catalog
        Core->>Core: Matches ["Ibuprofen", "Lisinopril"] in query string
        Core->>DB: SELECT * FROM drug_interactions WHERE (drug1='Ibuprofen' AND drug2='Lisinopril') ...
        DB-->>Core: Interaction Record (Moderate: NSAID may diminish antihypertensive effect)
        Core->>Core: Formats "VERIFIED MEDINTEL DATABASE CONTEXT"
    end

    Core->>AI: POST /api/ai/chat { message, conversation_id, verified_context, sources }

    rect rgb(255, 250, 245)
        Note over AI: Prompt Assembly (ChatML)
        AI->>AI: System prompt: "Never invent drug interactions... Ground strictly in context"
        AI->>AI: Injects verified context + recent 6 turns + user message
        AI->>AI: Qwen2.5-3B GGUF generates response
    end

    AI-->>Core: Returns JSON { success: true, message: "...", sources: [{"source": "DailyMed DDI"}] }
    Core-->>UI: 200 OK { response: "...", verifiedContext: "..." }
    UI->>User: Renders Assistant Message with Verified Badge & Citations
```

---

## 4. Inter-Service Communication & Data Protocols

### 4.1 Frontend $\longleftrightarrow$ Backend
- **Protocol**: HTTP/1.1 REST over TLS (in production) or plain HTTP (in local development).
- **Format**: JSON (`Content-Type: application/json`).
- **Authorization**: Bearer JWT tokens in `Authorization` header (`Authorization: Bearer eyJhbGciOi...`).
- **CORS Configuration**: Configured in `SecurityConfig.java` to permit `http://localhost:5173`, `http://localhost:3000`, `http://localhost:8080`, allowing headers `Authorization`, `Content-Type`, and methods `GET, POST, PUT, DELETE, OPTIONS`.

### 4.2 Backend $\longleftrightarrow$ AI Service
- **Protocol**: Synchronous HTTP REST via Spring `RestTemplate`.
- **Endpoints**:
  - `POST http://localhost:8000/api/ai/chat` (Multi-turn grounded chat)
  - `POST http://localhost:8000/api/ai/interaction` (Interaction explanation)
  - `POST http://localhost:8000/api/ai/drug-explanation` (Single drug safety summary)
  - `GET http://localhost:8000/health` (Liveness & CPU/RAM telemetry)
- **Timeouts**: Connect timeout 5,000ms; Read timeout 60,000ms (configured for local CPU inference duration).

### 4.3 Backend $\longleftrightarrow$ PostgreSQL Database
- **Protocol**: PostgreSQL Native Wire Protocol via JDBC.
- **Connection Pool**: HikariCP (maximum pool size: 10 connections, minimum idle: 5, connection timeout: 20,000ms).
- **ORM / Data Access**: Spring Data JPA with Hibernate 6.6.

---

## 5. Resilience & Fault Tolerance Mechanisms

1. **Graceful AI Service Degradation**:
   - If the FastAPI AI service is offline, unreachable, or encounters an out-of-memory exception, `AIService.java` catches `ResourceAccessException` and `RestClientException`.
   - The backend responds with a deterministic fallback message: `"MedIntel AI Service is currently unavailable. Please verify that FastAPI (port 8000) is online."`
   - The primary interaction checker remains **100% operational** because core interaction detection relies exclusively on PostgreSQL, completely decoupled from the AI engine.

2. **Null-Safety & Symmetric Interaction Resolution**:
   - Earlier revisions of `findInteractionBidirectional` returned a single `Optional<DrugInteraction>`, throwing an unhandled `IncorrectResultSizeDataAccessException` when multiple interaction source records existed for a drug pair.
   - Refactored in Phase 4.1 to return `List<DrugInteraction>`, sorting by highest severity tier (`Severe > Moderate > Mild`) and presenting the most critical clinical warning first.

3. **Database Connection Resilience**:
   - HikariCP pool validates connections with `SELECT 1` heartbeat tests to prevent stale socket dropouts during idle periods.
