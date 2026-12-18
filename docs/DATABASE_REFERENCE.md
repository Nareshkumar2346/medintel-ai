# MedIntel AI — Database Reference & Schema Architecture

## 1. Database Overview

- **Engine**: PostgreSQL 17.0 (64-bit)
- **Database Name**: `medintel_db`
- **Default Port**: `5432`
- **Connection Pool**: HikariCP (Max 10 connections)
- **Migration Framework**: Flyway (`V1__init.sql`, `V2__database_upgrade.sql`)
- **Total Registered Tables**: 17

```mermaid
erDiagram
    DRUGS ||--o{ DRUG_IDENTIFIERS : "identifies (1:N)"
    DRUGS ||--o{ DRUG_WARNINGS : "has boxed warning (1:N)"
    DRUGS ||--o{ DRUG_CONTRAINDICATIONS : "has contraindication (1:N)"
    DRUGS ||--o{ DRUG_COMPONENTS : "contains (1:N)"
    DRUGS ||--o{ USER_MEDICATIONS : "prescribed in (1:N)"
    USERS ||--o{ USER_MEDICATIONS : "owns (1:N)"
    USERS ||--o{ AUDIT_LOGS : "triggered by (1:N)"
    USERS ||--o{ INTERACTION_CHECKS : "performs (1:N)"
    INTERACTION_CHECKS ||--o{ INTERACTION_CHECK_ITEMS : "contains checked drugs (1:N)"
    USERS ||--o{ AI_CONVERSATIONS : "initiates (1:N)"
    AI_CONVERSATIONS ||--o{ AI_MESSAGES : "contains turns (1:N)"
    AI_MESSAGES ||--o{ AI_MESSAGE_EVIDENCE : "cites evidence (1:N)"

    DRUGS {
        bigint id PK
        varchar drug_name
        varchar generic_name
        varchar drug_class
        text description
        text common_side_effects
        text precautions
        varchar stereochemistry
        varchar canonical_atc
        varchar parent_drug_name
        varchar source
    }

    DRUG_INTERACTIONS {
        bigint id PK
        varchar drug1
        varchar drug2
        varchar severity
        text interaction
        text recommendation
        varchar source
    }

    DRUG_WARNINGS {
        bigint id PK
        bigint drug_id FK
        text warning_text
        varchar warning_type
    }

    DRUG_CONTRAINDICATIONS {
        bigint id PK
        bigint drug_id FK
        text contraindication_text
    }

    USERS {
        bigint id PK
        varchar email UK
        varchar password
        varchar name
        varchar role
    }
```

---

## 2. Table Inventory & Verified Row Counts

The database schema was comprehensively dumped and inspected via PostgreSQL `information_schema`. The table below lists all 17 tables, their primary responsibilities, and verified production row counts.

| Table Name | Primary Key | Total Columns | Verified Row Count | Functional Status in Codebase |
| :--- | :--- | :--- | :--- | :--- |
| `drugs` | `id` (bigint) | 15 | **3,346** | Active — Master medication catalog |
| `drug_interactions` | `id` (bigint) | 7 | **29,939** | Active — Authoritative DDI risk knowledgebase |
| `drug_identifiers` | `id` (bigint) | 6 | **3,914** | Active — RxNorm, NDC, UMLS cross-references |
| `drug_warnings` | `id` (bigint) | 6 | **56** | Active — FDA Boxed Warnings |
| `drug_contraindications` | `id` (bigint) | 5 | **88** | Active — FDA Absolute & Relative Contraindications |
| `drug_components` | `id` (bigint) | 6 | **6** | Active — Multi-ingredient combination mappings |
| `interaction_sources` | `id` (bigint) | 5 | **7** | Active — Registry of clinical DDI data providers |
| `dataset_versions` | `id` (bigint) | 6 | **6** | Active — Provenance tracking & ETL timestamps |
| `users` | `id` (bigint) | 5 | **6** | Active — Registered user accounts & roles |
| `user_medications` | `id` (bigint) | 8 | **1** | Active — Saved patient medicine cabinet |
| `audit_logs` | `id` (bigint) | 6 | **1** | Active — Administrative security audit trail |
| `ai_conversations` | `id` (bigint) | 4 | **0** | **Schema Present — Unpopulated** (In-memory Python buffer) |
| `ai_messages` | `id` (bigint) | 6 | **0** | **Schema Present — Unpopulated** (In-memory Python buffer) |
| `ai_message_evidence` | `id` (bigint) | 6 | **0** | **Schema Present — Unpopulated** (In-memory Python buffer) |
| `interaction_checks` | `id` (bigint) | 6 | **0** | **Schema Present — Unpopulated** (`History.jsx` mock gap) |
| `interaction_check_items`| `id` (bigint) | 9 | **0** | **Schema Present — Unpopulated** (`History.jsx` mock gap) |
| `drug_sources` | `id` (bigint) | 5 | **0** | Schema Present — Superseded by `dataset_versions` |

---

## 3. Detailed Table Schema Definitions

### 3.1 `drugs` Table (3,346 Rows)
Master drug entity table supporting name searches, stereochemical cross-referencing, and class categorization.
- `id` (`BIGINT`, PK, Auto-increment)
- `drug_name` (`VARCHAR(255)`, NOT NULL, Indexed)
- `generic_name` (`VARCHAR(255)`)
- `drug_class` (`VARCHAR(255)`)
- `description` (`TEXT`)
- `dosage_form` (`VARCHAR(255)`)
- `standard_dosage` (`VARCHAR(255)`)
- `common_side_effects` (`TEXT`)
- `precautions` (`TEXT`)
- `contraindications` (`TEXT`)
- `created_at` (`TIMESTAMP`, Default `CURRENT_TIMESTAMP`)
- `stereochemistry` (`VARCHAR(100)`) — Flags optical enantiomers (e.g. `(R)-enantiomer`, `Racemate`)
- `canonical_atc` (`VARCHAR(50)`) — WHO Anatomical Therapeutic Chemical classification code
- `parent_drug_name` (`VARCHAR(255)`) — Links chiral variants to primary parent molecule
- `source` (`VARCHAR(100)`) — Tracks origin (`OPENFDA_LABEL`, `MANUAL_CLINICAL`)

### 3.2 `drug_interactions` Table (29,939 Rows)
Authoritative pairwise medication interactions.
- `id` (`BIGINT`, PK, Auto-increment)
- `drug1` (`VARCHAR(255)`, NOT NULL, Indexed)
- `drug2` (`VARCHAR(255)`, NOT NULL, Indexed)
- `severity` (`VARCHAR(50)`, Indexed) — `Major`, `Moderate`, `Minor`
- `interaction` (`TEXT`, NOT NULL) — Pharmacological mechanism and clinical outcome
- `recommendation` (`TEXT`) — Actionable clinical countermeasure
- `source` (`VARCHAR(100)`) — Provenance (`DAILYMED_DDI`, `FDA_DRUG_LABEL`)

### 3.3 `drug_identifiers` Table (3,914 Rows)
Cross-reference identifiers linking MedIntel drugs to federal and international registries.
- `id` (`BIGINT`, PK, Auto-increment)
- `drug_id` (`BIGINT`, FK $\to$ `drugs.id`, Indexed)
- `identifier_type` (`VARCHAR(50)`) — `RXNORM_CUI`, `NDC`, `UNII`, `CAS_NUMBER`
- `identifier_value` (`VARCHAR(255)`, Indexed)
- `description` (`VARCHAR(255)`)
- `created_at` (`TIMESTAMP`)

### 3.4 `drug_warnings` Table (56 Rows)
FDA Black Box warnings and clinical alerts.
- `id` (`BIGINT`, PK, Auto-increment)
- `drug_id` (`BIGINT`, FK $\to$ `drugs.id`, Indexed)
- `warning_text` (`TEXT`, NOT NULL)
- `warning_type` (`VARCHAR(100)`) — `BOXED_WARNING`, `HEPATOTOXICITY`, `QT_PROLONGATION`
- `source` (`VARCHAR(100)`)
- `created_at` (`TIMESTAMP`)

### 3.5 `drug_contraindications` Table (88 Rows)
Clinical contraindications extracted from verified package inserts.
- `id` (`BIGINT`, PK, Auto-increment)
- `drug_id` (`BIGINT`, FK $\to$ `drugs.id`, Indexed)
- `contraindication_text` (`TEXT`, NOT NULL)
- `severity_level` (`VARCHAR(50)`) — `ABSOLUTE`, `RELATIVE`
- `created_at` (`TIMESTAMP`)

---

## 4. Key Performance Indexes

To support sub-10ms queries across ~30,000 interactions and ~3,500 drug entities, PostgreSQL utilizes the following b-tree indexes:

```sql
-- Fast case-insensitive drug name search
CREATE INDEX idx_drugs_name_lower ON drugs (LOWER(drug_name));
CREATE INDEX idx_drugs_generic_lower ON drugs (LOWER(generic_name));

-- Fast symmetric interaction lookup
CREATE INDEX idx_interactions_pair_symmetric ON drug_interactions (LOWER(drug1), LOWER(drug2));
CREATE INDEX idx_interactions_pair_reverse ON drug_interactions (LOWER(drug2), LOWER(drug1));
CREATE INDEX idx_interactions_severity ON drug_interactions (severity);

-- Foreign key lookups
CREATE INDEX idx_warnings_drug_id ON drug_warnings (drug_id);
CREATE INDEX idx_contraindications_drug_id ON drug_contraindications (drug_id);
CREATE INDEX idx_identifiers_drug_id ON drug_identifiers (drug_id);
```

---

## 5. Architectural Gap Analysis: Schema vs. Runtime Usage

1. **Audit of `interaction_checks` & `interaction_check_items` (0 Rows)**:
   - The Flyway migration `V2__database_upgrade.sql` defined complete audit logging tables for interaction history.
   - However, `DrugInteractionService.java` currently executes `SELECT` lookups only. It does not invoke an `interactionCheckRepository.save(...)` statement.
   - *Result*: The database is structurally primed to support full historical interaction logging, but the Java service requires a single JPA write step to activate this feature.

2. **Audit of `ai_conversations` & `ai_messages` (0 Rows)**:
   - Tables exist to record multi-turn chat sessions, user prompts, AI responses, token counts, and cited evidence references (`ai_message_evidence`).
   - The FastAPI AI service maintains state in an ephemeral Python dictionary.
   - *Result*: Migrating chat history persistence from the Python dictionary to these PostgreSQL tables is a straightforward P1 enhancement.
