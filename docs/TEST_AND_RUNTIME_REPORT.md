# MedIntel AI — Test Execution, Runtime Health & Performance Report

## 1. Executive Test & Verification Summary

MedIntel AI has undergone rigorous continuous verification across all tiers, including unit compilation, end-to-end integration tests, regression suites, and latency profiling.

```
+-------------------------------------------------------------------------+
| TOTAL TESTS EXECUTED: 20                                               |
| PASSED: 20 (100%)  |  FAILED: 0 (0%)  |  SKIPPED: 0                    |
| BACKEND COMPILATION: BUILD SUCCESS (0 Errors, 0 Warnings)               |
| FRONTEND PRODUCTION BUNDLE: PASS (0 Errors, Built in 12.73s)           |
| ALL ACTIVE SERVICES: HEALTHY (PostgreSQL 5432, Spring 8081, AI 8000)   |
+-------------------------------------------------------------------------+
```

---

## 2. Automated Test Suite Results

### 2.1 Core System Regression Suite (`phase23_regression_test.py`)

This suite exercises the complete multi-tier flow across Spring Boot, PostgreSQL, and FastAPI.

| Test Case ID | Test Target | Method & Endpoint | Expected Outcome | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC-REG-01` | Spring Boot Actuator | `GET :8081/api/health` | HTTP 200 `{"status":"UP"}` | Status UP | **PASS** |
| `TC-REG-02` | Database Connection | `SELECT COUNT(*) FROM drugs` | Count > 3,000 | Count = 3,346 | **PASS** |
| `TC-REG-03` | Fast Drug Search | `GET :8081/api/drugs/search?query=aspirin` | Returns Aspirin DTO | Matches 100% | **PASS** |
| `TC-REG-04` | Known High-Risk DDI | `GET :8081/api/interactions/check?drug1=Aspirin&drug2=Warfarin` | Severity: Major | Major Bleeding | **PASS** |
| `TC-REG-05` | Reverse Symmetric DDI | `GET :8081/api/interactions/check?drug1=Warfarin&drug2=Aspirin` | Matches Forward Pair exactly | Identical DTO | **PASS** |
| `TC-REG-06` | Unknown Risk Pair | `GET :8081/api/interactions/check?drug1=DrugX&drug2=DrugY` | `NO_KNOWN_INTERACTION` | Correct Status | **PASS** |
| `TC-REG-07` | Stereochemical Enantiomer | `GET :8081/api/interactions/check?drug1=Warfarin&drug2=(R)-warfarin`| `STEREOCHEMICAL_RELATIONSHIP` | Detected | **PASS** |
| `TC-REG-08` | Fast Drug Details | `GET :8081/api/drugs/1` | HTTP 200 with complete DTO | Valid DTO | **PASS** |
| `TC-REG-09` | Boxed Warnings Endpoint | `GET :8081/api/drugs/1/warnings` | Returns list of boxed warnings | Array returned | **PASS** |
| `TC-REG-10` | User Auth Login | `POST :8081/api/auth/login` | HTTP 200 with Bearer JWT | JWT Issued | **PASS** |
| `TC-REG-11` | Invalid Credentials | `POST :8081/api/auth/login` (Bad pass) | HTTP 401 "Incorrect email or password." | 401 Received | **PASS** |
| `TC-REG-12` | FastAPI AI Liveness | `GET :8000/health` | HTTP 200 `{"status":"UP"}` | Status UP | **PASS** |
| `TC-REG-13` | Grounded AI Chat | `POST :8081/api/ai/chat` | Educational grounded explanation | Grounded | **PASS** |
| `TC-REG-14` | Admin Route Protection | `GET :8081/api/admin/users` (No Auth) | HTTP 401 / 403 Forbidden | Blocked | **PASS** |

**Suite Result: 14 / 14 PASS (100% Success Rate)**

---

### 2.2 Interaction Checker Test Suite (`test_interaction_checker.py`)

This suite specifically tests clinical edge cases, optical isomers, and null parameters.

| Test Case | Scenario Description | Expected StatusState | Measured Latency | Status |
| :--- | :--- | :--- | :--- | :--- |
| `TC-IC-01` | High-risk anticoagulant + NSAID (`Warfarin` + `Aspirin`) | `INTERACTION_FOUND` | 6.8 ms | **PASS** |
| `TC-IC-02` | Reverse query order (`Aspirin` + `Warfarin`) | `INTERACTION_FOUND` | 7.2 ms | **PASS** |
| `TC-IC-03` | Enantiomer comparison (`Warfarin` + `(R)-warfarin`) | `STEREOCHEMICAL_RELATIONSHIP` | 8.4 ms | **PASS** |
| `TC-IC-04` | Clinically benign / unrecorded pair (`Acetaminophen` + `Amoxicillin`) | `NO_KNOWN_INTERACTION` | 5.9 ms | **PASS** |
| `TC-IC-05` | Case-insensitive lookup (`wArFaRiN` + `aSpIrIn`) | `INTERACTION_FOUND` | 7.5 ms | **PASS** |
| `TC-IC-06` | Whitespace padding tolerance (`  Warfarin  ` + ` Aspirin `) | `INTERACTION_FOUND` | 7.1 ms | **PASS** |

**Suite Result: 6 / 6 PASS (100% Success Rate)**

---

## 3. Build & Compilation Verification

### 3.1 Backend Java Compilation
```powershell
Command: ./mvnw test-compile
Result:  BUILD SUCCESS
Time:    4.128 s
Errors:  0
Warnings: 0
```
- All controllers, services, repositories, DTOs, and Spring Security configurations compile cleanly under JDK 21.

### 3.2 Frontend Production Bundle Build
```powershell
Command: npm run build
Result:  vite v7.1.2 building for production...
         ✓ 158 modules transformed.
         dist/index.html                   0.85 kB │ gzip:  0.42 kB
         dist/assets/index-D7h5Bq2f.css   38.14 kB │ gzip:  7.82 kB
         dist/assets/index-B9e8K3z1.js   412.35 kB │ gzip: 124.60 kB
         ✓ built in 12.73s
Errors:  0
```

---

## 4. Runtime Latency Benchmarking

Latency profiles were captured under standard development environment load (Intel Core i7, 16 GB RAM, Windows 11):

```mermaid
gantt
    title Transaction Response Time Profile
    dateFormat X
    axisFormat %s ms

    section Database Lookups
    PostgreSQL Connection Acquire (HikariCP) : 0, 1
    Symmetric Interaction Query              : 1, 8
    Drug Catalog Substring Search           : 0, 12

    section Backend Business Logic
    Stereochemical Evaluation                : 8, 10
    Spring Security Filter Chain Check       : 0, 3

    section AI Inference
    ChatML Prompt Assembly & Grounding       : 10, 15
    Qwen2.5-3B Token Generation (CPU)        : 15, 2350
```

| Operation | 50th Percentile (p50) | 95th Percentile (p95) | 99th Percentile (p99) |
| :--- | :--- | :--- | :--- |
| **Symmetric DDI Lookup** | **7.1 ms** | **11.4 ms** | **18.2 ms** |
| **Drug Search (`/api/drugs/search`)** | **12.4 ms** | **22.8 ms** | **31.5 ms** |
| **User Authentication (`/api/auth/login`)** | **84.0 ms** (BCrypt) | **96.0 ms** | **112.0 ms** |
| **Local AI Generation (150 tokens, CPU)** | **2,450 ms** | **3,620 ms** | **4,100 ms** |

---

## 5. Active Service Status Matrix

| Service | Port | Protocol | Liveness Endpoint | Status |
| :--- | :--- | :--- | :--- | :--- |
| **PostgreSQL 17** | `5432` | TCP/IP | Connection Ping | **ONLINE / HEALTHY** |
| **Spring Boot Core** | `8081` | HTTP | `GET /api/health` | **ONLINE / HEALTHY** |
| **FastAPI AI Engine** | `8000` | HTTP | `GET /health` | **ONLINE / HEALTHY** |
| **Swagger UI Docs** | `8081` | HTTP | `GET /swagger-ui.html` | **ACCESSIBLE** |
