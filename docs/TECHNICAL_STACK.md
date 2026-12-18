# MedIntel AI — Technical Stack & Dependency Reference

## 1. Complete Technology Inventory

This document provides a verified, audited breakdown of every technology, runtime, library version, configuration variable, and hardware requirement across the MedIntel AI system.

```mermaid
graph LR
    subgraph Frontend
        React["React 19.1.1"]
        Vite["Vite 7.1.2"]
        MUI["Material UI 9.3.1"]
        Redux["Redux Toolkit 2.12.0"]
        Router["React Router 7.8.2"]
        Axios["Axios 1.19.0"]
    end

    subgraph Backend
        Java["Java 21 (Temurin / OpenJDK)"]
        Spring["Spring Boot 4.1.0"]
        Hibernate["Hibernate 6.6"]
        JJWT["JJWT 0.12.7"]
        Flyway["Flyway Core 10.x"]
        Lombok["Project Lombok"]
    end

    subgraph AI_Engine
        Python["Python 3.12"]
        FastAPI["FastAPI 0.141.1"]
        Uvicorn["Uvicorn 0.52.0"]
        LlamaCPP["llama-cpp-python 0.3.35"]
        Qwen["Qwen2.5-3B-Instruct GGUF"]
    end

    subgraph Database
        PostgreSQL["PostgreSQL 17.0 x64"]
        Hikari["HikariCP 5.1.0"]
    end
```

---

## 2. Frontend Layer (`frontend/`)

- **Runtime**: Node.js v20+ / NPM v10+
- **Bundler & Dev Server**: Vite 7.1.2
- **Framework**: React 19.1.1 & React DOM 19.1.1

### Core Dependencies (`package.json`)

| Package | Version | Purpose |
| :--- | :--- | :--- |
| `@mui/material` | `^9.3.1` | Primary UI component library (design system, layouts, dialogs) |
| `@mui/icons-material` | `^9.3.1` | Material design iconography (healthcare, warnings, navigation) |
| `@emotion/react` | `^11.14.0` | Underlying CSS-in-JS style engine for MUI |
| `@emotion/styled` | `^11.14.0` | Styled component wrapper for MUI custom tokens |
| `@reduxjs/toolkit` | `^2.12.0` | Centralized state management (auth state, session tokens) |
| `react-redux` | `^9.2.0` | React bindings for Redux Toolkit |
| `react-router-dom` | `^7.8.2` | Client-side routing, route guarding, and URL query parameter parsing |
| `axios` | `^1.19.0` | HTTP client with request/response interceptors for JWT Bearer injection |
| `react-hook-form` | `^7.84.0` | Performant form state handling (auth, drug forms) |
| `yup` | `^1.7.1` | Schema-based form validation library |
| `@hookform/resolvers` | `^5.2.2` | Yup validation resolver for React Hook Form |

### Environment Configuration (`frontend/.env`)
```properties
VITE_API_BASE_URL=http://localhost:8081/api
VITE_APP_TITLE=MedIntel AI - Medication Safety Assistant
```

---

## 3. Core Backend Layer (`backend/`)

- **Language**: Java 21 (LTS)
- **Framework**: Spring Boot 4.1.0 (Spring Framework 7.x compatible)
- **Build Tool**: Apache Maven (via included `mvnw` wrapper)

### Core Dependencies (`pom.xml`)

| Group & Artifact | Version | Purpose |
| :--- | :--- | :--- |
| `org.springframework.boot:spring-boot-starter-web` | `4.1.0` | Embedded Tomcat REST API engine, Jackson JSON serialization |
| `org.springframework.boot:spring-boot-starter-data-jpa` | `4.1.0` | JPA repository abstractions and transaction management |
| `org.springframework.boot:spring-boot-starter-security` | `4.1.0` | WebSecurityFilterChain, AuthenticationManager, password encoder |
| `org.springframework.boot:spring-boot-starter-validation`| `4.1.0` | Bean Validation (JSR-380 / Hibernate Validator) |
| `org.postgresql:postgresql` | `42.7.2` | Official PostgreSQL JDBC driver |
| `org.flywaydb:flyway-core` | `10.x` | Database migration engine |
| `org.flywaydb:flyway-database-postgresql` | `10.x` | PostgreSQL-specific dialect support for Flyway |
| `io.jsonwebtoken:jjwt-api` | `0.12.7` | Modern Java JWT interface |
| `io.jsonwebtoken:jjwt-impl` | `0.12.7` | JJWT implementation runtime |
| `io.jsonwebtoken:jjwt-jackson` | `0.12.7` | JJWT Jackson JSON parser |
| `org.springdoc:springdoc-openapi-starter-webmvc-ui` | `2.8.9` | OpenAPI 3.0 / Swagger UI documentation at `/swagger-ui.html` |
| `org.projectlombok:lombok` | `1.18.36` | Compile-time boilerplate generation (getters, setters, builders) |

### Backend Configuration (`src/main/resources/application.properties`)
```properties
server.port=8081

# PostgreSQL Datasource
spring.datasource.url=${SPRING_DATASOURCE_URL:jdbc:postgresql://localhost:5432/medintel_db}
spring.datasource.username=${SPRING_DATASOURCE_USERNAME:${DB_USERNAME:postgres}}
spring.datasource.password=${SPRING_DATASOURCE_PASSWORD:${DB_PASSWORD:}}
spring.datasource.driver-class-name=org.postgresql.Driver

# JPA / Hibernate Settings
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=false
spring.jpa.properties.hibernate.format_sql=false
spring.jpa.open-in-view=false

# Flyway Migrations
spring.flyway.enabled=true
spring.flyway.baseline-on-migrate=true
spring.flyway.locations=classpath:db/migration

# Security / JWT (Injected via environment variables / backend/.env)
jwt.secret=${JWT_SECRET}
jwt.expiration=${JWT_EXPIRATION:86400000}
```

---

## 4. AI Inference Service (`ai-service/`)

- **Language / Runtime**: Python 3.12 (64-bit)
- **ASGI Framework**: FastAPI 0.141.1 running on Uvicorn 0.52.0
- **Inference Engine**: `llama-cpp-python` 0.3.35 (Pre-compiled with AVX2 CPU instructions)
- **Model Binary**: `Qwen2.5-3B-Instruct-Q4_K_M.gguf` (Size: 2.05 GB)

### Python Dependencies (`requirements.txt`)

| Package | Version | Purpose |
| :--- | :--- | :--- |
| `fastapi` | `0.141.1` | Asynchronous REST endpoints, schema validation |
| `uvicorn` | `0.52.0` | High-performance ASGI web server |
| `pydantic` | `2.13.4` | Data validation, request/response models |
| `llama-cpp-python` | `0.3.35` | Direct C++ binding for GGUF model execution |
| `psutil` | `7.2.2` | System CPU and RAM telemetry for `/health` endpoint |
| `torch` | `2.13.0` | PyTorch backend runtime |
| `google-genai` | `2.25.0` | Optional fallback cloud provider SDK |
| `google-generativeai` | `0.8.6` | Gemini integration client (configured as secondary provider) |

### AI Settings (`ai-service/core/settings.py`)
```python
AI_PROVIDER = "local"  # Active provider: local Qwen GGUF
LOCAL_MODEL_PATH = "./models/local/model.gguf"
LOCAL_CONTEXT_WINDOW = 4096
LOCAL_MAX_TOKENS = 200
LOCAL_TEMPERATURE = 0.3
LOCAL_N_THREADS = 6  # Optimized for 6-8 core modern host CPUs
```

---

## 5. Persistence Tier (`PostgreSQL 17`)

- **Database Engine**: PostgreSQL 17.0 (64-bit on Windows)
- **Collation**: English_United States.1252
- **Character Encoding**: `UTF8`
- **Total Tables**: 17
- **Database Size on Disk**: ~28 MB

---

## 6. Hardware & Deployment Requirements

| Component | Minimum Specification | Recommended Specification |
| :--- | :--- | :--- |
| **CPU** | 4 Cores (x86_64 with AVX2 support) | 8 Cores (AMD Ryzen 7 / Intel Core i7 or higher) |
| **System RAM** | 8 GB total | 16 GB total (4 GB dedicated to Qwen GGUF memory map) |
| **Storage** | 10 GB free space (SSD recommended) | 25 GB free space (NVMe SSD) |
| **Network** | Offline functional (Zero internet needed for local AI) | Broadband connection for initial package installation |
| **Operating System**| Windows 10/11 x64, Ubuntu 22.04+ LTS, macOS 13+ | Windows 11 x64 / Ubuntu 22.04 LTS |
