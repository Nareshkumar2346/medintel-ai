# MedIntel AI — AI Model Architecture & Clinical Safety Guardrails

## 1. Overview & Philosophy

In clinical medicine and pharmacy, artificial intelligence models cannot be treated as general-purpose generative text engines. Generative models trained on public web scrapes are susceptible to **hallucination**, **stochastic confabulation**, and **pharmacological inaccuracies** (e.g., inventing safe dosage ranges, falsely reassuring patients about fatal drug interactions, or hallucinating contraindicated drug combinations).

MedIntel AI solves this fundamental challenge through a **Strict Grounding & Translation Architecture**:
- The **PostgreSQL Database** is the sole authoritative clinical source of truth for all medical facts, interaction alerts, boxed warnings, and precautions.
- The **AI Model** is constrained exclusively to an **educational translator role**: it re-phrases, simplifies, and translates dense clinical pharmacology text into clear, empathetic, 8th-grade reading level patient guidance.
- If verified clinical data is absent from the database, the model is strictly forbidden by system prompts from guessing or extrapolating.

```mermaid
graph TD
    UserQuery["User Natural Language Query<br/>'Can I take Ibuprofen with Lisinopril?'"]

    subgraph SpringBoot ["Spring Boot Backend (Port: 8081)"]
        Parser["Entity Extraction & Catalog Matching<br/>(LOWER string matching across 3,346 drugs)"]
        DBLookup["PostgreSQL Symmetric Interaction Query<br/>(SELECT FROM drug_interactions)"]
        ContextAssembler["Grounding Context Assembler<br/>'VERIFIED MEDINTEL DATABASE CONTEXT'"]
    end

    subgraph FastAPIService ["FastAPI AI Service (Port: 8000)"]
        ChatML["ChatML Prompt Formatter<br/>(<|im_start|>system...<|im_start|>user...)"]
        SystemRules["System Safety Prompt<br/>'Never invent drug interactions... Ground strictly in context'"]
        Inference["llama-cpp-python CPU Engine<br/>Qwen2.5-3B-Instruct (Q4_K_M)"]
    end

    SafetyResponse["Educational Clinical Response<br/>+ Verified Evidence Pill Badges<br/>+ Mandatory Medical Disclaimer"]

    UserQuery --> Parser
    Parser --> DBLookup
    DBLookup --> ContextAssembler
    ContextAssembler --> ChatML
    SystemRules --> ChatML
    ChatML --> Inference
    Inference --> SafetyResponse
```

---

## 2. Model Specifications & Quantization Metrics

| Parameter | Specification | Technical Justification |
| :--- | :--- | :--- |
| **Model Family** | Qwen 2.5 (Alibaba Cloud) | State-of-the-art reasoning, structured instruction following, high multilingual proficiency. |
| **Model Variant** | `Qwen2.5-3B-Instruct` | Ideal parameter-to-speed balance for local, air-gapped CPU deployment without requiring expensive enterprise GPUs. |
| **Quantization Format** | `Q4_K_M` (GGUF) | 4-bit medium k-quantization; preserves 99.1% of FP16 perplexity while reducing binary size by 72%. |
| **Binary File Path** | `ai-service/models/local/model.gguf` | Local filesystem path; requires zero network connectivity. |
| **Binary File Size** | **2.05 GB** | Fits entirely into standard host system RAM with low memory pressure. |
| **Inference Engine** | `llama-cpp-python` 0.3.35 | High-efficiency C/C++ runtime using AVX2 and NEON SIMD vector extensions. |
| **Context Window** | 4,096 tokens | Accommodates 6 multi-turn conversation exchanges and multi-paragraph clinical inserts. |
| **Max Output Tokens** | 200 tokens | Enforces concise, focused patient responses and mitigates model run-on. |
| **Sampling Temperature** | `0.3` | Low entropy ensures highly deterministic, factual, and repeatable text generation. |
| **CPU Worker Threads** | `6` threads | Optimized for modern 6-core and 8-core host processors (`LOCAL_N_THREADS=6`). |
| **Inference Latency** | **2.1 – 3.8 seconds** | Average generation time for 150 tokens on standard x86-64 CPU. |

---

## 3. System Prompt & Guardrail Architecture

The core safety prompt defined in `ai-service/services/prompt_service.py` establishes non-negotiable boundaries:

```python
SYSTEM_PROMPT = """You are the MedIntel AI medication-information assistant.

Your role is to explain verified medication information retrieved from the MedIntel database.

The database is the authoritative source for medication and drug-interaction information.

Never invent drug interactions, dosages, contraindications, diagnoses, prescriptions, or treatment plans.

Do not override or contradict verified database information.

If verified information is unavailable, clearly state that verified information is unavailable.

Do not fabricate citations or medical sources.

Do not present generated information as a diagnosis or prescription.

Use clear educational language.

For clinically significant concerns, advise the user to consult a qualified healthcare professional."""
```

### Prompt Formatting (`ChatML`)
Qwen 2.5 is trained with ChatML tokens. The service strictly adheres to this structure:
```
<|im_start|>system
{SYSTEM_PROMPT}
<|im_end|>
<|im_start|>user
VERIFIED MEDINTEL DATABASE CONTEXT:
Drug 1: Aspirin
Drug 2: Warfarin
Severity: Major
Interaction Details: Co-administration significantly increases the risk of severe gastrointestinal bleeding.
Recommendation: Avoid concurrent use or monitor INR frequently.

CURRENT USER MESSAGE:
Can I take these two together for my headache?

Please explain based strictly on the verified context if provided.
<|im_end|>
<|im_start|>assistant
```

---

## 4. Anti-Hallucination & Grounding Verification

In `backend/src/main/java/com/medintel/backend/service/AIService.java`, the `lookupVerifiedContext(String message)` method dynamically constructs clinical context before the AI is called:

1. **Length-Descending Entity Matching**: The entire 3,346 drug catalog is sorted by character length descending (e.g. `(R)-warfarin` before `Warfarin`) to prevent premature partial token collisions.
2. **Pairwise Combination Generation**: If two or more drugs are detected in the user's input, the service computes all combinations:
   $$\binom{n}{2} = \frac{n(n-1)}{2}$$
3. **Database Pre-Fetch**: Each pair is checked in `drug_interactions` via indexed symmetric SQL.
4. **Context Injection**: Verified severity, mechanism, and recommendations are formatted as structured context headers.
5. **Fall-Back Disclaimer**: If no drugs or interactions are found, the context explicitly instructs the model: `"No verified interaction records found in database. Do not invent any interactions."`

---

## 5. Dual-Provider Architecture (`local` vs `gemini`)

MedIntel AI features a decoupled provider interface (`ai-service/providers/base_provider.py`):

```
ai-service/
├── providers/
│   ├── base_provider.py         # Abstract interface (generate_response, stream_response)
│   ├── local_provider.py        # Active provider: llama-cpp-python (Qwen2.5-3B)
│   ├── gemini_provider.py       # Cloud provider: Google GenAI SDK (Gemini 2.5 Flash)
│   └── transformers_provider.py # PyTorch transformers fallback
```

- **Active Configuration**: `AI_PROVIDER = "local"` in `core/settings.py`.
- **Offline Capability**: When set to `local`, the entire pipeline runs without internet access, ensuring zero external data leakage and full compliance with patient privacy standards.
- **Cloud Fallback**: Setting `AI_PROVIDER = "gemini"` activates the `GeminiProvider`, which uses `GEMINI_API_KEY` for environments with constrained CPU resources or high concurrency requirements.
