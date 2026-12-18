import docx
from docx.shared import Inches, Pt
from report_docx_builder_helpers import (
    create_styled_table,
    add_caption
)

def build_toc_and_weekly_tables(doc, add_chapter_title):
    # 5. TABLE OF CONTENTS
    add_chapter_title("TABLE OF CONTENTS")
    toc_data = [
        ("ACKNOWLEDGEMENT", "I"),
        ("ABSTRACT", "II"),
        ("LIST OF FIGURES", "VI"),
        ("LIST OF TABLES", "VII"),
        ("LIST OF ABBREVIATIONS", "VIII"),
        ("WEEKLY OVERVIEW OF PROJECT ACTIVITIES", "IX"),
        ("1. INTRODUCTION", "1"),
        ("   1.1 Introduction to Artificial Intelligence in Healthcare", "1"),
        ("   1.2 Drug-Drug Interactions and Their Clinical Significance", "1"),
        ("   1.3 Existing Challenges in Medication Safety", "2"),
        ("   1.4 Problem Statement", "2"),
        ("   1.5 Objectives of MedIntel AI", "3"),
        ("   1.6 Scope of the Project", "3"),
        ("   1.7 Proposed System Overview", "3"),
        ("   1.8 Tools and Technologies Used", "4"),
        ("2. LITERATURE SURVEY AND BACKGROUND", "5"),
        ("   2.1 Drug-Drug Interaction Detection Systems", "5"),
        ("   2.2 Machine Learning Applications in Drug Safety", "5"),
        ("   2.3 Deep Learning and NLP in Healthcare", "5"),
        ("   2.4 Drug Knowledge Bases and Structured Medical Data", "6"),
        ("   2.5 Existing Systems and Their Limitations", "6"),
        ("   2.6 Research Gap and Proposed Contribution", "6"),
        ("3. SYSTEM ARCHITECTURE AND CORE SUBSYSTEMS", "8"),
        ("   3.1 Overall System Architecture", "8"),
        ("   3.2 Frontend Architecture", "8"),
        ("   3.3 Java Spring Boot Backend Architecture", "9"),
        ("   3.4 Python AI Microservice Architecture", "9"),
        ("   3.5 REST API Communication", "9"),
        ("   3.6 Drug Interaction Detection Workflow", "10"),
        ("   3.7 Machine Learning Prediction Workflow", "10"),
        ("   3.8 Authentication and Authorization", "11"),
        ("   3.9 User Workflow and System Modules", "12"),
        ("4. DATABASE DESIGN AND ENGINEERING", "14"),
        ("   4.1 Database Architecture", "14"),
        ("   4.2 PostgreSQL Database Overview", "14"),
        ("   4.3 Entity Relationship Diagram", "14"),
        ("   4.4 Database Tables and Their Attributes", "15"),
        ("   4.5 Primary Keys and Foreign Key Relationships", "15"),
        ("   4.6 Drug Interaction Data Model", "16"),
        ("   4.7 Data Normalization and Integrity", "16"),
        ("   4.8 Database Query and Indexing Strategy", "16"),
        ("5. IMPLEMENTATION DETAILS AND CODE ANALYSIS", "18"),
        ("   5.1 Frontend Implementation", "18"),
        ("   5.2 React Components and Routing", "18"),
        ("   5.3 Backend Application Configuration", "18"),
        ("   5.4 REST API Controller Implementation", "18"),
        ("   5.5 Spring Security and JWT Authentication", "19"),
        ("   5.6 Password Encryption Using BCrypt", "19"),
        ("   5.7 Python FastAPI Service", "20"),
        ("   5.8 AI Model Loading and Prediction", "20"),
        ("   5.9 Drug Interaction Analysis Pipeline", "20"),
        ("   5.10 Frontend-Backend-AI Integration", "20"),
        ("6. MACHINE LEARNING METHODOLOGY AND ALGORITHMS", "21"),
        ("   6.1 Introduction to Drug Interaction Prediction", "21"),
        ("   6.2 Dataset Description and Data Provenance", "21"),
        ("   6.3 Data Cleaning and Preprocessing", "21"),
        ("   6.4 Feature Engineering", "21"),
        ("   6.5 Model Architecture", "22"),
        ("   6.6 Model Training and Validation", "22"),
        ("   6.7 Prediction Workflow", "22"),
        ("   6.8 Model Evaluation Metrics", "22"),
        ("   6.9 Drug Interaction Severity Classification", "23"),
        ("   6.10 Prediction Limitations and Safety Considerations", "23"),
        ("7. SYSTEM TESTING AND EXPERIMENTAL RESULTS", "24"),
        ("   7.1 Testing Methodology", "24"),
        ("   7.2 Frontend Testing", "24"),
        ("   7.3 Backend API Testing", "24"),
        ("   7.4 Authentication Testing", "25"),
        ("   7.5 Database Testing", "25"),
        ("   7.6 AI Prediction Testing", "25"),
        ("   7.7 Integration Testing", "25"),
        ("   7.8 Error Handling and Validation", "25"),
        ("   7.9 Performance Evaluation", "25"),
        ("   7.10 Security Verification", "26"),
        ("8. CONCLUSION AND FUTURE SCOPE", "28"),
        ("   8.1 Project Conclusion", "28"),
        ("   8.2 Summary of Implemented Modules", "28"),
        ("   8.3 Technical Contributions", "28"),
        ("   8.4 Current System Limitations", "28"),
        ("   8.5 Future Enhancements", "29"),
        ("REFERENCES", "30"),
        ("APPENDIX: API ENDPOINTS & IMPLEMENTATION DETAILS", "32")
    ]
    create_styled_table(doc, ["CHAPTER NO.", "TITLE", "PAGE NO."],
                        [(item[0].split('.')[0].strip() if '.' in item[0] and not item[0].startswith(' ') else '',
                          item[0].split('.', 1)[1].strip() if '.' in item[0] and not item[0].startswith(' ') else item[0].strip(),
                          item[1]) for item in toc_data],
                        [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=8.5, pad_v=30)

    doc.add_page_break()

    # 6. LIST OF FIGURES
    add_chapter_title("LIST OF FIGURES")
    figures_list = [
        ("Figure 1.1", "Clinical Adverse Drug Event (ADE) Cascade and Computational Interventions", "2"),
        ("Figure 1.2", "Agile Full-Stack & Machine Learning Delivery Lifecycle", "4"),
        ("Figure 2.1", "Architectural Comparison of Static Lookup Tables vs Pure Cloud LLMs vs Grounded Hybrid AI", "7"),
        ("Figure 3.1", "Overall MedIntel AI Multi-Tier Enterprise Architecture", "8"),
        ("Figure 3.2", "Level-1 Data Flow Diagram (DFD) for Drug Interaction Safety Checking", "9"),
        ("Figure 3.3", "Relational Entity-Relationship (ER) Schema of PostgreSQL medintel_db", "14"),
        ("Figure 3.4", "Dual-Engine Stereochemistry-Aware Interaction Checking Flowchart", "10"),
        ("Figure 3.5", "Multi-Source Medical Evidence Retrieval & Local LLM Prompt Grounding Pipeline", "11"),
        ("Figure 3.6", "JWT Stateless Authentication & Role-Based Access Control (RBAC) Flowchart", "12"),
        ("Figure 3.7", "End-to-End Interaction Request Sequence Diagram", "12"),
        ("Figure 3.8", "Physical and Logical Deployment Topography Across Container Runtimes", "12"),
        ("Figure 4.1", "Database Entity Distribution & Verified Clinical Interaction Volume", "17"),
        ("Figure 6.1", "Machine Learning & Local Qwen2.5-3B Quantized Inference Pipeline", "22"),
        ("Figure 7.1", "Empirical Subsystem Latency Distribution Across Architectural Tiers", "26"),
        ("Figure 7.2", "MedIntel AI Production UI Interface & Clinical Evaluation Card", "27")
    ]
    create_styled_table(doc, ["FIGURE NO.", "TITLE", "PAGE NO."], figures_list,
                        [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=8.5, pad_v=35)

    doc.add_page_break()

    # 7. LIST OF TABLES
    add_chapter_title("LIST OF TABLES")
    tables_list = [
        ("Table V.1", "Week 1 Activities - Project Inception & Clinical Requirements Formulation", "IX"),
        ("Table V.2", "Week 2 Activities - System Architecture & Database Schema Engineering", "IX"),
        ("Table V.3", "Week 3 Activities - Backend Scaffolding & JPA Entity Modeling", "X"),
        ("Table V.4", "Week 4 Activities - Security Hardening, JWT Authentication & BCrypt", "X"),
        ("Table V.5", "Week 5 Activities - AI Microservice & Asynchronous Evidence Retrieval", "XI"),
        ("Table V.6", "Week 6 Activities - Local Quantized LLM Integration & Enantiomer Logic", "XI"),
        ("Table V.7", "Week 7 Activities - React 19 Frontend Development & UI Refinement", "XII"),
        ("Table V.8", "Week 8 Activities - System Testing, Benchmarking & Report Compilation", "XII"),
        ("Table 2.1", "Comparative Analysis of Cytochrome P450 Enzymatic Isoforms in DDIs", "5"),
        ("Table 3.1", "MedIntel AI Role-Based Access Control (RBAC) Permission Matrix", "11"),
        ("Table 3.2", "REST API Communication Contracts Across Architectural Tiers", "9"),
        ("Table 4.1", "Core Relational Database Schema Entity Mappings & Constraints", "15"),
        ("Table 4.2", "Database Indexing Strategy, Clustered Keys & Query Optimization", "16"),
        ("Table 6.1", "DDI Dataset Preprocessing, Cleaning & Normalization Summary", "21"),
        ("Table 7.1", "System Verification Test Suite, Test Procedures & Pass Criteria", "24"),
        ("Table 7.2", "High-Concurrency Subsystem Latency Benchmarks and Throughput", "25"),
        ("Table 7.3", "AI Inference Latency & Quantized Local LLM CPU Benchmarks", "25"),
        ("Table A.1", "MedIntel AI Core Backend & Microservice REST Endpoints", "32")
    ]
    create_styled_table(doc, ["TABLE NO.", "TITLE", "PAGE NO."], tables_list,
                        [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=8.5, pad_v=35)

    doc.add_page_break()

    # 8. LIST OF ABBREVIATIONS
    add_chapter_title("LIST OF ABBREVIATIONS")
    abbrev_list = [
        ("ADE", "Adverse Drug Event"),
        ("AI", "Artificial Intelligence"),
        ("API", "Application Programming Interface"),
        ("ATC", "Anatomical Therapeutic Chemical Classification System"),
        ("BCrypt", "Adaptive Cryptographic Key Derivation Function"),
        ("CDSS", "Clinical Decision Support System"),
        ("CID", "Compound Identifier (PubChem)"),
        ("CPU", "Central Processing Unit"),
        ("CYP", "Cytochrome P450 Enzyme Superfamily"),
        ("DDI", "Drug-Drug Interaction"),
        ("DFD", "Data Flow Diagram"),
        ("DTO", "Data Transfer Object"),
        ("EHR", "Electronic Health Record"),
        ("FDA", "United States Food and Drug Administration"),
        ("GGUF", "GPT-Generated Unified Format (Quantized LLM Tensor Weights)"),
        ("IDOR", "Insecure Direct Object Reference"),
        ("INR", "International Normalized Ratio"),
        ("JWT", "JSON Web Token"),
        ("LLM", "Large Language Model"),
        ("LRU", "Least Recently Used Cache Eviction Policy"),
        ("MUI", "Material-UI Component Library"),
        ("NLP", "Natural Language Processing"),
        ("OWASP", "Open Web Application Security Project"),
        ("RBAC", "Role-Based Access Control"),
        ("REST", "Representational State Transfer"),
        ("RxCUI", "RxNorm Concept Unique Identifier"),
        ("SPA", "Single Page Application"),
        ("SPL", "Structured Product Labeling (XML Standard)"),
        ("TTL", "Time-To-Live (Cache Expiration Duration)"),
        ("WCAG", "Web Content Accessibility Guidelines")
    ]
    create_styled_table(doc, ["ACRONYM", "EXPANSION / DESCRIPTION"], abbrev_list,
                        [Inches(1.5), Inches(4.9)], font_size=8.5, pad_v=24)

    doc.add_page_break()

    # 9. WEEKLY OVERVIEW OF PROJECT ACTIVITIES
    add_chapter_title("WEEKLY OVERVIEW OF PROJECT ACTIVITIES")

    # Table V.1
    add_caption(doc, "Table V.1: Week 1 Activities - Project Inception & Clinical Requirements Formulation", "table")
    w1_data = [
        ("WEEK 1", "07.09.2026", "Monday", "Orientation, Department briefing and Clinical Medication Safety problem formulation."),
        ("WEEK 1", "08.09.2026", "Tuesday", "Development Environment Setup: OpenJDK 21, Maven 3.9, PostgreSQL 17/18, Python 3.12 venv, React 19."),
        ("WEEK 1", "09.09.2026", "Wednesday", "Requirement Analysis: Clinical distinction between Pharmacokinetic and Pharmacodynamic interactions."),
        ("WEEK 1", "10.09.2026", "Thursday", "Investigating authoritative data standards: RxNorm, Anatomical Therapeutic Chemical (ATC), and PubChem CIDs."),
        ("WEEK 1", "11.09.2026", "Friday", "Formulating non-diagnostic Clinical Decision Support System (CDSS) boundary definitions."),
        ("WEEK 1", "12.09.2026", "Saturday", "Reviewing existing computerized provider order entry (CPOE) alert fatigue limitations.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w1_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.2
    add_caption(doc, "Table V.2: Week 2 Activities - System Architecture & Database Schema Engineering", "table")
    w2_data = [
        ("WEEK 2", "14.09.2026", "Monday", "Designing multi-tier topography: React 19 SPA, Spring Boot 4 API, PostgreSQL 17, and FastAPI AI service."),
        ("WEEK 2", "15.09.2026", "Tuesday", "DDI Dataset Ingestion: Analyzing raw callset containing 36,889 source interaction pairs."),
        ("WEEK 2", "16.09.2026", "Wednesday", "Data Preprocessing: Filtering self-interactions, malformed entries, and standardizing salt/ester variations."),
        ("WEEK 2", "17.09.2026", "Thursday", "Relational Entity Modeling: Drafting DDL for drugs, drug_interactions, drug_warnings, and audit_logs."),
        ("WEEK 2", "18.09.2026", "Friday", "Flyway Migration Setup: Authoring V2__database_upgrade.sql for provenance and stereochemical columns."),
        ("WEEK 2", "19.09.2026", "Saturday", "B-Tree Indexing Strategy: Configuring composite lowercase indexes on drug1 and drug2 columns.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w2_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.3
    add_caption(doc, "Table V.3: Week 3 Activities - Backend Scaffolding & JPA Entity Modeling", "table")
    w3_data = [
        ("WEEK 3", "21.09.2026", "Monday", "Spring Boot Scaffolding: Configuring Maven pom.xml with Spring Data JPA, Web, Security, and Validation."),
        ("WEEK 3", "22.09.2026", "Tuesday", "JPA Entity Mapping: Developing Drug, DrugInteraction, User, and UserMedication persistent models."),
        ("WEEK 3", "23.09.2026", "Wednesday", "Repository Layer: Implementing Spring Data interfaces with native and JPQL query methods."),
        ("WEEK 3", "24.09.2026", "Thursday", "Service Layer Implementation: Building DrugInteractionService with symmetric pair resolution."),
        ("WEEK 3", "25.09.2026", "Friday", "Controller Layer: Exposing REST endpoints for drug searching (/api/drugs) and interaction checks."),
        ("WEEK 3", "26.09.2026", "Saturday", "Global Exception Handling: Standardizing ApiResponse error formats and HTTP status codes.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w3_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.4
    add_caption(doc, "Table V.4: Week 4 Activities - Security Hardening, JWT Authentication & BCrypt", "table")
    w4_data = [
        ("WEEK 4", "28.09.2026", "Monday", "Spring Security 6 Configuration: Building stateless SecurityFilterChain and disabling CSRF for REST."),
        ("WEEK 4", "29.09.2026", "Tuesday", "BCrypt Integration: Implementing salt-hashed password storage with work factor of 10."),
        ("WEEK 4", "30.09.2026", "Wednesday", "JWT Token Pipeline: Implementing HMAC-SHA256 token issuance with 24-hour expiration."),
        ("WEEK 4", "01.10.2026", "Thursday", "JwtAuthenticationFilter: Intercepting inbound HTTP headers, extracting Bearer tokens, and setting context."),
        ("WEEK 4", "02.10.2026", "Friday", "Role-Based Access Control (RBAC): Enforcing ROLE_USER for cabinet and ROLE_ADMIN for catalog mutations."),
        ("WEEK 4", "03.10.2026", "Saturday", "Security Auditing: Verifying registration role enforcement to prevent privilege escalation attacks.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w4_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.5
    add_caption(doc, "Table V.5: Week 5 Activities - AI Microservice & Asynchronous Evidence Retrieval", "table")
    w5_data = [
        ("WEEK 5", "05.10.2026", "Monday", "Python FastAPI Scaffolding: Setting up Uvicorn ASGI server on port 8000 with CORS middleware."),
        ("WEEK 5", "06.10.2026", "Tuesday", "MedicalEvidenceRetriever: Building multi-source evidence scrapers for openFDA, DailyMed, and MedlinePlus."),
        ("WEEK 5", "07.10.2026", "Wednesday", "Structured Product Labeling (SPL) Parsing: Extracting Boxed Warnings, Contraindications, and Indications."),
        ("WEEK 5", "08.10.2026", "Thursday", "Evidence Cache Architecture: Implementing thread-safe LRU cache storing 500 bundles with 900s TTL."),
        ("WEEK 5", "09.10.2026", "Friday", "Evidence Grounding Pipeline: Formatting medical citations into structured JSON envelopes."),
        ("WEEK 5", "10.10.2026", "Saturday", "FastAPI Endpoints: Implementing /health, /api/ai/status, /predict, /chat, and /evidence routes.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w5_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.6
    add_caption(doc, "Table V.6: Week 6 Activities - Local Quantized LLM Integration & Enantiomer Logic", "table")
    w6_data = [
        ("WEEK 6", "12.10.2026", "Monday", "LLM Selection & Download: Downloading Qwen2.5-3B-Instruct quantized to 4-bit GGUF (1.96 GB)."),
        ("WEEK 6", "13.10.2026", "Tuesday", "llama-cpp-python Integration: Configuring CPU inference with 4 compute threads and 2048 token context."),
        ("WEEK 6", "14.10.2026", "Wednesday", "Enantiomer Resolution: Implementing stereochemical logic identifying enantiomeric pairs (e.g. Warfarin)."),
        ("WEEK 6", "15.10.2026", "Thursday", "Dual-Engine Checking: Orchestrating database fast-path lookup with asynchronous AI evidence retrieval."),
        ("WEEK 6", "16.10.2026", "Friday", "Prompt Engineering: Crafting clinical system prompt enforcing evidence fidelity and disclaimers."),
        ("WEEK 6", "17.10.2026", "Saturday", "Benchmarking local inference latency across single-drug queries and complex multi-drug regimens.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w6_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.7
    add_caption(doc, "Table V.7: Week 7 Activities - React 19 Frontend Development & UI Refinement", "table")
    w7_data = [
        ("WEEK 7", "19.10.2026", "Monday", "React 19 Setup: Initializing Vite 7 build toolchain and configuring Material-UI 9 components."),
        ("WEEK 7", "20.10.2026", "Tuesday", "Routing Architecture: Designing AppRoutes with ProtectedRoute and AdminRoute guards."),
        ("WEEK 7", "21.10.2026", "Wednesday", "Interaction Checker UI: Building drug search autocomplete with debounce and chips selection."),
        ("WEEK 7", "22.10.2026", "Thursday", "Evaluation Card Design: Rendering severity badges, mechanism text, and DailyMed SPL hyperlinks."),
        ("WEEK 7", "23.10.2026", "Friday", "UI Refinement: Adding password visibility toggle eye buttons to Login and Registration pages."),
        ("WEEK 7", "24.10.2026", "Saturday", "Dark Theme Stabilization: Storing palette preference in localStorage with WCAG 2.1 AA contrast.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w7_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    # Table V.8
    add_caption(doc, "Table V.8: Week 8 Activities - System Testing, Benchmarking & Report Compilation", "table")
    w8_data = [
        ("WEEK 8", "26.10.2026", "Monday", "JUnit 5 Testing: Executing unit and MockMvc integration tests across Spring Boot controllers."),
        ("WEEK 8", "27.10.2026", "Tuesday", "FastAPI Pytest: Verifying evidence retrieval parsers and local Qwen inference fallbacks."),
        ("WEEK 8", "28.10.2026", "Wednesday", "Performance Benchmarking: Profiling database lookup (7.71 ms) and API throughput."),
        ("WEEK 8", "29.10.2026", "Thursday", "Security Verification: OWASP Top 10 penetration testing, IDOR prevention, and CORS checks."),
        ("WEEK 8", "30.10.2026", "Friday", "Technical Project Report: Documenting architecture, mathematical formulas, and results."),
        ("WEEK 8", "31.10.2026", "Saturday", "Final Verification: Reviewing report formatting, PDF compilation, and project submission.")
    ]
    create_styled_table(doc, ["WEEK", "DATE", "DAY", "NAME OF THE TOPIC/MODULE COMPLETED"], w8_data,
                        [Inches(1.1), Inches(1.2), Inches(1.2), Inches(2.9)], font_size=8.5, pad_v=28)

    doc.add_page_break()
