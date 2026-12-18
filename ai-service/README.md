# MedIntel AI Microservice — Local CPU AI Module & Medication Safety Chatbot

This microservice provides non-hallucinating, database-backed medication intelligence for **MedIntel AI** using a **100% Local CPU AI Engine** (`Qwen2.5-3B-Instruct` GGUF) via `llama-cpp-python`. It also preserves support for an optional Google Gemini provider (`gemini-3.8-flash`).

---

## Technical Overview

- **Default Engine**: Local CPU Inference via `llama-cpp-python` (`Qwen2.5-3B-Instruct-Q4_K_M.gguf`)
- **Optional Engine**: Google Gemini API (`gemini-3.8-flash`) via `AI_PROVIDER=gemini`
- **Framework**: FastAPI + Uvicorn + Pydantic + psycopg2
- **Port**: `8000`
- **Model Path**: `models/local/model.gguf` (Git ignored)
- **Database**: PostgreSQL (`medintel_db`) — Authoritative source of truth for verified drug metadata & DDIs

---

## Environment Configuration

Configure your setting in `ai-service/.env`:

```env
# Active Provider Mode ("local" or "gemini")
AI_PROVIDER=local

# Local CPU AI Model Settings
LOCAL_MODEL_PATH=./models/local/model.gguf
LOCAL_MODEL_CONTEXT_SIZE=4096
LOCAL_MODEL_THREADS=6
LOCAL_MODEL_MAX_TOKENS=512
LOCAL_CHAT_HISTORY_LIMIT=10

# Optional Gemini Settings (Only used when AI_PROVIDER=gemini)
GEMINI_API_KEY=
GEMINI_MODEL=gemini-3.8-flash
```

> [!IMPORTANT]
> When `AI_PROVIDER=local`, no external API keys or cloud requests are required. All inference is executed locally on CPU.

---

## Setup & Download Commands

### 1. Download Local GGUF Model (~1.96 GB)
```powershell
cd /d "C:\Naresh\PERSONAL\WORK\MedIntel\ai-service"
venv\Scripts\python.exe scripts\download_model.py
```

### 2. Run Unmatched Drug Diagnostic & Quality Analysis
```powershell
venv\Scripts\python.exe scripts\analyze_unmatched_drugs.py
```

### 3. Import Verified Datasets into PostgreSQL
```powershell
cd /d "C:\Naresh\PERSONAL\WORK\MedIntel\backend"
..\ai-service\venv\Scripts\python.exe scripts\import_medintel_data.py
```

---

## API Endpoints

- `GET /health`: Lightweight service health check (`status: UP`, provider, model).
- `GET /api/ai/status`: Returns provider status (`READY`, `MODEL_NOT_FOUND`, `MODEL_LOAD_ERROR`) and empirical metrics.
- `POST /api/ai/chat`: Session-aware chatbot endpoint with database verification context.
- `POST /api/ai/chat/reset`: Clears session history for a conversation ID.
- `POST /predict` / `POST /api/ai/predict`: Evaluates general medication questions.
- `POST /drug/explain` / `POST /api/ai/drug-explanation`: Generates patient-friendly explanations for verified drug data.
- `POST /interaction/` / `POST /api/ai/interaction`: Explains verified drug-drug interactions.

---

## Exact Startup Commands

### AI Service (FastAPI):
```powershell
cd /d "C:\Naresh\PERSONAL\WORK\MedIntel\ai-service"
venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

### Backend (Spring Boot):
```powershell
cd /d "C:\Naresh\PERSONAL\WORK\MedIntel\backend"
.\mvnw.cmd spring-boot:run
```

### Frontend (React + Vite):
```powershell
cd /d "C:\Naresh\PERSONAL\WORK\MedIntel\frontend"
npm run dev
```
