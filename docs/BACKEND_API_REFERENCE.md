# MedIntel AI — Backend REST API Reference

## 1. Overview & Security Policy

The MedIntel AI backend runs on **Java 21** and **Spring Boot 4.1.0** on port `8081`. The API follows RESTful conventions and uses JSON payloads.

### Security Configuration Overview (`SecurityConfig.java`)

```
Public Endpoints (No Bearer Token Required):
- POST /api/auth/register
- POST /api/auth/login
- GET  /api/drugs/**
- GET  /api/interactions/**
- POST /api/interactions/explain
- POST /api/ai/**
- GET  /api/health/**
- GET  /swagger-ui/**
- GET  /v3/api-docs/**

Authenticated User Endpoints (Requires ROLE_USER or ROLE_ADMIN):
- GET  /api/users/profile
- PUT  /api/users/profile
- GET  /api/user/medications/**
- POST /api/user/medications
- DELETE /api/user/medications/{id}

Admin Endpoints (Strictly Requires ROLE_ADMIN):
- GET  /api/admin/**
- POST /api/admin/**
- PUT  /api/admin/**
- DELETE /api/admin/**
- POST /api/drugs (Admin Create)
- PUT  /api/drugs/{id} (Admin Update)
- DELETE /api/drugs/{id} (Admin Delete)
```

---

## 2. Authentication Controller (`/api/auth`)

### 2.1 User Registration
- **Method & Path**: `POST /api/auth/register`
- **Access**: Public
- **Request Body**:
```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "password": "Password123!"
}
```
- **Response** (`200 OK`):
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "type": "Bearer",
  "id": 7,
  "name": "Jane Doe",
  "email": "jane@example.com",
  "role": "ROLE_USER"
}
```
- **Error Responses**: `400 Bad Request` ("Email already in use").

### 2.2 User Login
- **Method & Path**: `POST /api/auth/login`
- **Access**: Public
- **Request Body**:
```json
{
  "email": "jane@example.com",
  "password": "Password123!"
}
```
- **Response** (`200 OK`): Same as registration payload.
- **Error Responses**: `401 Unauthorized` ("Incorrect email or password.").

---

## 3. Drug Catalog Controller (`/api/drugs`)

### 3.1 Get All Drugs (Paginated or Full List)
- **Method & Path**: `GET /api/drugs`
- **Access**: Public
- **Query Parameters**: None
- **Response** (`200 OK`):
```json
[
  {
    "id": 1,
    "drugName": "Aspirin",
    "genericName": "acetylsalicylic acid",
    "drugClass": "Nonsteroidal Anti-inflammatory Drug (NSAID)",
    "description": "Analgesic, antipyretic, and antiplatelet agent.",
    "dosageForm": "Tablet",
    "standardDosage": "81 mg - 325 mg orally daily",
    "commonSideEffects": "Dyspepsia, nausea, gastrointestinal ulceration",
    "precautions": "Avoid in active bleeding or severe renal impairment",
    "contraindications": "Peptic ulcer disease, aspirin-exacerbated respiratory disease",
    "stereochemistry": null,
    "canonicalAtc": "B01AC06",
    "parentDrugName": null,
    "source": "FDA_LABEL"
  }
]
```

### 3.2 Search Drugs by Name or Class
- **Method & Path**: `GET /api/drugs/search?query={keyword}`
- **Access**: Public
- **Response** (`200 OK`): List of matching `DrugResponse` objects.

### 3.3 Get Drug Details by ID
- **Method & Path**: `GET /api/drugs/{id}`
- **Access**: Public
- **Response** (`200 OK`): Single `DrugResponse` object.
- **Error Response**: `404 Not Found` if ID does not exist.

### 3.4 Get Drug Boxed Warnings
- **Method & Path**: `GET /api/drugs/{id}/warnings`
- **Access**: Public
- **Response** (`200 OK`): List of FDA boxed warning strings associated with the drug.

### 3.5 Get Drug Contraindications
- **Method & Path**: `GET /api/drugs/{id}/contraindications`
- **Access**: Public
- **Response** (`200 OK`): List of verified clinical contraindications.

---

## 4. Interaction Checker Controller (`/api/interactions`)

### 4.1 Check Pairwise Interaction Risk
- **Method & Path**: `GET /api/interactions/check`
- **Access**: Public
- **Query Parameters**:
  - `drug1`: String (e.g. `Warfarin`)
  - `drug2`: String (e.g. `Aspirin`)
- **Service Flow**:
  1. `DrugInteractionService` fetches `Drug` records for both inputs.
  2. Evaluates stereochemical relationship (checks if one drug is an optical isomer or stereoisomer of the other).
  3. Executes symmetric bidirectional query:
     ```sql
     SELECT * FROM drug_interactions
     WHERE (LOWER(drug1)=LOWER(:d1) AND LOWER(drug2)=LOWER(:d2))
        OR (LOWER(drug1)=LOWER(:d2) AND LOWER(drug2)=LOWER(:d1))
     ORDER BY CASE severity WHEN 'Major' THEN 1 WHEN 'Moderate' THEN 2 ELSE 3 END;
     ```
- **Response** (`200 OK` — Interaction Found):
```json
{
  "statusState": "INTERACTION_FOUND",
  "message": "Clinical drug interaction identified.",
  "interaction": {
    "id": 1402,
    "drug1": "Aspirin",
    "drug2": "Warfarin",
    "severity": "Major",
    "interaction": "Co-administration significantly increases the risk of severe gastrointestinal bleeding.",
    "recommendation": "Avoid concurrent use or monitor INR frequently if co-prescription is clinically mandatory.",
    "source": "DAILYMED_DDI"
  }
}
```
- **Response** (`200 OK` — Stereochemical Relationship):
```json
{
  "statusState": "STEREOCHEMICAL_RELATIONSHIP",
  "message": "Stereochemical Enantiomer Pair Detected.",
  "interaction": {
    "drug1": "(R)-warfarin",
    "drug2": "Warfarin",
    "severity": "High",
    "interaction": "These substances are stereochemical enantiomers sharing identical active metabolites.",
    "recommendation": "Do not co-administer without specialized pharmacokinetic dosing."
  }
}
```
- **Response** (`200 OK` — No Known Interaction):
```json
{
  "statusState": "NO_KNOWN_INTERACTION",
  "message": "No verified interaction documented in MedIntel database.",
  "interaction": null
}
```

### 4.2 Explain Interaction with AI
- **Method & Path**: `POST /api/interactions/explain`
- **Access**: Public
- **Request Body**:
```json
{
  "drug1": "Aspirin",
  "drug2": "Warfarin"
}
```
- **Response** (`200 OK`): Plain text patient-friendly educational explanation generated by local Qwen model grounded on database facts.

---

## 5. AI Assistant Controller (`/api/ai`)

### 5.1 Multi-Turn Conversational Assistant
- **Method & Path**: `POST /api/ai/chat`
- **Access**: Public
- **Request Body**:
```json
{
  "message": "Can I take Ibuprofen if I am on Lisinopril?",
  "conversation_id": "session-xyz-789"
}
```
- **Service Flow**:
  1. `AIService.java` scans `drugs` table for matched entities (`Ibuprofen`, `Lisinopril`).
  2. Queries `drug_interactions` for pairwise context.
  3. Prepares grounded payload and calls FastAPI `POST http://localhost:8000/api/ai/chat`.
- **Response** (`200 OK`):
```json
{
  "success": true,
  "response": "Taking Ibuprofen with Lisinopril may reduce the blood-pressure-lowering effect of Lisinopril and increase the risk of kidney impairment...",
  "verifiedContext": "VERIFIED MEDINTEL DATABASE CONTEXT:\n- Ibuprofen + Lisinopril: Moderate Interaction...",
  "sources": [
    { "source": "DailyMed DDI", "type": "Database Grounding" }
  ]
}
```

### 5.2 Reset Conversation Session
- **Method & Path**: `POST /api/ai/chat/reset`
- **Request Body**: `{ "conversation_id": "session-xyz-789" }`
- **Response** (`200 OK`): `{ "success": true, "message": "Conversation history cleared." }`

---

## 6. User Cabinet Controller (`/api/user/medications`)

- **Get Cabinet**: `GET /api/user/medications` (Returns user's saved prescriptions)
- **Add to Cabinet**: `POST /api/user/medications` (Body: `{ "drugId": 1, "dosage": "81mg daily", "frequency": "Once daily" }`)
- **Delete from Cabinet**: `DELETE /api/user/medications/{id}`

---

## 7. Admin Controller (`/api/admin`)

- **Get Dashboard Statistics**: `GET /api/admin/stats`
  - Returns total drug counts, interaction counts, registered users, and system uptime.
- **Get All Users**: `GET /api/admin/users`
- **Update User Role**: `PUT /api/admin/users/{id}/role` (Body: `{ "role": "ROLE_ADMIN" }`)
- **Delete User**: `DELETE /api/admin/users/{id}`
- **Get Audit Logs**: `GET /api/admin/audit-logs`
