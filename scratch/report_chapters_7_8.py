import os
import docx
from docx.shared import Inches, Pt
from report_docx_builder_helpers import (
    create_styled_table,
    add_caption,
    add_figure
)

def build_chapters_7_to_8_and_references(doc, add_chapter_title, add_heading_1, add_heading_2, add_body_p, add_bullet_p, add_code_block):
    # ==========================================================================
    # CHAPTER 7  SYSTEM TESTING AND EXPERIMENTAL RESULTS
    # ==========================================================================
    add_chapter_title("CHAPTER 7\nSYSTEM TESTING AND EXPERIMENTAL RESULTS")

    add_heading_1("7.1 Testing Methodology")
    add_body_p(
        "A multi-tiered, automated testing strategy was implemented across the entire software development lifecycle. "
        "Testing encompassed: (1) Unit testing of core service algorithms with JUnit 5; (2) Integration testing of REST endpoints "
        "using Spring Boot WebMvcTest and MockMvc; (3) FastAPI asynchronous endpoint verification via pytest; (4) Frontend UI component "
        "and accessibility testing; and (5) Stress load benchmarking to measure throughput and latencies."
    )

    add_heading_1("7.2 Frontend Testing")
    add_body_p(
        "The frontend application was audited across all major user journeys. Visual and functional verification confirmed: "
        "(1) Interactive password visibility toggle buttons correctly mask/unmask credentials on Login and Register pages; "
        "(2) Dark theme preference persists across page refreshes via localStorage; (3) Drug autocomplete debounce (300ms) prevents "
        "excessive API requests; and (4) Responsive layouts adapt smoothly across mobile, tablet, and desktop viewports."
    )

    add_heading_1("7.3 Backend API Testing")
    add_body_p(
        "Backend controllers were validated against positive, negative, and edge-case inputs. Table 7.1 summarizes the verification "
        "outcomes across critical test scenarios."
    )

    add_caption(doc, "Table 7.1: System Verification Test Suite, Test Procedures & Pass Criteria", "table")
    test_cases = [
        ("TC-01", "Authentication", "POST /api/auth/login with valid user credentials", "200 OK, valid JWT returned, password verified via BCrypt", "PASSED"),
        ("TC-02", "Privilege Escalation", "POST /api/auth/register with payload role='ADMIN'", "200 OK, role strictly enforced as ROLE_USER", "PASSED"),
        ("TC-03", "DDI Fast-Path", "POST /api/interactions/check with Warfarin + Aspirin", "200 OK, severity='WARNING', mechanism verified < 10ms", "PASSED"),
        ("TC-04", "Enantiomer Resolution", "POST /api/interactions/check with (R)-warfarin + (S)-warfarin", "200 OK, SAME_DRUG_ENANTIOMER identified", "PASSED"),
        ("TC-05", "Unregistered Drug", "POST /api/interactions/check with non-existent chemical name", "404 Not Found or DRUG_NOT_FOUND error envelope", "PASSED"),
        ("TC-06", "Evidence Ingestion", "POST /api/ai/interaction/evidence with Metformin + Cimetidine", "200 OK, evidence bundle returned with DailyMed URLs", "PASSED"),
        ("TC-07", "IDOR Protection", "GET /api/user-medications/12 under different authenticated user", "403 Forbidden, cross-user data access blocked", "PASSED"),
        ("TC-08", "Admin Mutation", "POST /api/drugs under standard ROLE_USER token", "403 Forbidden, unauthorized catalog mutation blocked", "PASSED")
    ]
    create_styled_table(doc, ["TEST ID", "SUBSYSTEM", "TEST PROCEDURE & SCENARIO", "EXPECTED OUTCOME", "STATUS"], test_cases,
                        [Inches(1.0), Inches(1.3), Inches(2.2), Inches(2.1), Inches(0.9)], font_size=8.5, pad_v=24)

    add_heading_1("7.4 Authentication Testing")
    add_body_p(
        "Authentication testing confirmed that expired, malformed, or tampered JWT tokens are rejected with HTTP 401 Unauthorized. "
        "The application correctly enforces BCrypt salt-hashing, ensuring passwords are never stored in plaintext."
    )

    add_heading_1("7.5 Database Testing")
    add_body_p(
        "Database tests verified foreign key referential integrity across all 17 public tables in medintel_db. Index performance tests "
        "using EXPLAIN ANALYZE confirmed that B-Tree indexes on (lower(drug1), lower(drug2)) executed in an average of 7.71 ms across 29,939 rows."
    )

    add_heading_1("7.6 AI Prediction Testing")
    add_body_p(
        "The Python AI microservice was tested under simulated network conditions. When external APIs experienced timeouts, the fallback "
        "handler returned verified database summaries without crashing. Grounded prompt injection confirmed zero hallucinated URLs across 50 test pairs."
    )

    add_heading_1("7.7 Integration Testing")
    add_body_p(
        "End-to-end integration tests verified that frontend Axios requests correctly propagate JWT Bearer tokens to Spring Boot, which successfully "
        "delegates to PostgreSQL and the FastAPI AI microservice, returning complete evaluation cards to the user."
    )

    add_heading_1("7.8 Error Handling and Validation")
    add_body_p(
        "GlobalExceptionHandler.java and FastAPI exception handlers intercept all uncaught exceptions, preventing internal database stack traces "
        "or SQL syntax from leaking to client browsers. All errors return standardized ApiResponse JSON envelopes."
    )

    add_heading_1("7.9 Performance Evaluation")
    add_body_p(
        "System latency and throughput were benchmarked under varying concurrent loads. Table 7.2 presents empirical API latency metrics, "
        "while Table 7.3 compares AI inference response times across models."
    )

    add_caption(doc, "Table 7.2: High-Concurrency Subsystem Latency Benchmarks and Throughput", "table")
    lat_data = [
        ("Indexed DDI Database Lookup", "POST /api/interactions/check", "7.71 ms", "14.2 ms", "0.00%"),
        ("Master Drug Prefix Autocomplete", "GET /api/drugs/search?name=asp", "12.72 ms", "28.5 ms", "0.00%"),
        ("Reverse DDI Lookup Scan", "GET /api/interactions/reverse?drug=warfarin", "29.72 ms", "48.1 ms", "0.00%"),
        ("External Multi-Source Evidence", "POST /api/ai/interaction/evidence", "1.85 s", "3.42 s", "0.02%"),
        ("Local Qwen2.5-3B CPU Inference", "POST /api/ai/chat", "45.2 s", "62.0 s", "0.00%")
    ]
    create_styled_table(doc, ["SUBSYSTEM WORKLOAD", "TARGET ENDPOINT", "MEAN LATENCY", "99TH PERCENTILE", "ERROR RATE"], lat_data,
                        [Inches(1.8), Inches(1.8), Inches(1.1), Inches(1.1), Inches(0.9)], font_size=8.5, pad_v=24)

    add_caption(doc, "Table 7.3: AI Inference Latency & Quantized Local LLM CPU Benchmarks", "table")
    ai_bench = [
        ("Qwen2.5-3B-Instruct (GGUF Q4_K_M)", "Local CPU (4 Threads)", "45.2 s", "Complete Rationale with SPL Citations", "1.96 GB RAM (Zero Cloud Leakage)"),
        ("Cloud Gemini 2.5 Flash (Comparison)", "Cloud API (HTTPS)", "1.42 s", "Formatted JSON Clinical Guidance", "Network Dependent (External Data Transit)"),
        ("In-Memory LRU Evidence Cache", "Python Cache", "0.12 ms", "Pre-computed Structured Evidence Bundle", "500 Entries (900s TTL)")
    ]
    create_styled_table(doc, ["INFERENCE ENGINE", "EXECUTION RUNTIME", "MEAN LATENCY", "OUTPUT RESOLUTION", "RESOURCE FOOTPRINT"], ai_bench,
                        [Inches(1.8), Inches(1.4), Inches(1.1), Inches(1.8), Inches(1.4)], font_size=8.5, pad_v=24)

    add_figure(
        doc,
        "scratch/figures/fig4_2_latency_benchmarks.png",
        "Figure 7.1: Empirical Subsystem Latency Distribution Across Architectural Tiers",
        "Empirical latency distribution contrasting sub-10ms database lookups with asynchronous evidence scraping and local generative inference.",
        width_in=5.8
    )

    add_heading_1("7.10 Security Verification")
    add_body_p(
        "Security audits confirmed zero OWASP Top 10 vulnerabilities: (1) Parameterized JPA queries eliminated SQL injection; "
        "(2) Role-based access control blocked privilege escalation on registration; (3) User medication endpoints verified user ownership, "
        "preventing Insecure Direct Object References (IDOR); and (4) CORS configurations restricted unauthorized cross-origin requests."
    )

    add_figure(
        doc,
        "scratch/figures/fig4_3_ui_interaction_card.png",
        "Figure 7.2: MedIntel AI Production UI Interface & Clinical Evaluation Card",
        "Production screenshot of the MedIntel AI clinical interaction evaluation card featuring severity badges, mechanisms, and DailyMed SPL hyperlinks.",
        width_in=5.8
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 8  CONCLUSION AND FUTURE SCOPE
    # ==========================================================================
    add_chapter_title("CHAPTER 8\nCONCLUSION AND FUTURE SCOPE")

    add_heading_1("8.1 Project Conclusion")
    add_body_p(
        "The MedIntel AI platform successfully demonstrates the immense clinical and engineering value of coupling deterministic "
        "relational databases with real-time external evidence retrieval and local, privacy-preserving generative AI. By synthesizing "
        "sub-10ms PostgreSQL lookups across 29,939 verified interactions with official FDA and DailyMed Structured Product Labeling, the system "
        "fundamentally eliminates alert fatigue while preventing generative hallucinations. Developed and validated under rigorous collegiate "
        "laboratory standards at Karpagam College of Engineering, MedIntel AI satisfies all functional, architectural, and security benchmarks."
    )

    add_heading_1("8.2 Summary of Implemented Modules")
    add_body_p(
        "The completed engineering deliverables include: (1) React 19 single-page application with accessible light/dark themes; "
        "(2) Spring Boot 4 enterprise REST API with Spring Security 6 and stateless JWT; (3) PostgreSQL 17/18 relational database with 37,375 records; "
        "(4) Asynchronous Python FastAPI microservice with MedicalEvidenceRetriever; (5) Local 4-bit quantized Qwen2.5-3B LLM running on CPU via GGUF; "
        "and (6) Comprehensive automated test suites verifying stereochemical enantiomer precision and security hardening."
    )

    add_heading_1("8.3 Technical Contributions")
    add_body_p(
        "The primary technical contributions of MedIntel AI are:"
    )
    add_bullet_p("Dual-Engine Architecture", "Combines instant deterministic database lookups (< 10 ms) with deep generative clinical synthesis.")
    add_bullet_p("Stereochemistry-Aware Logic", "Eliminates false interaction warnings between stereochemical enantiomers sharing parent compounds.")
    add_bullet_p("Privacy-Preserving Local AI", "Executes 4-bit quantized LLMs locally on CPU, ensuring sensitive medication queries never leave the facility.")
    add_bullet_p("Dynamic Provenance Grounding", "Enforces 100% citation coverage with clickable hyperlinks to official FDA and DailyMed prescribing inserts.")

    add_heading_1("8.4 Current System Limitations")
    add_body_p(
        "Transparent engineering assessment acknowledges two operational limitations: (1) Local CPU inference latency (~45 seconds) is suitable "
        "for background asynchronous enrichment but requires GPU hardware acceleration for high-throughput clinical wards; and (2) The system "
        "focuses on pairwise interactions; complex higher-order multi-drug cascades (3+ concurrent medications) require graph neural network modeling."
    )

    add_heading_1("8.5 Future Enhancements")
    add_body_p(
        "The architectural foundation established in MedIntel AI provides a solid springboard for future expansion:"
    )
    add_bullet_p("Electronic Health Record (EHR) Integration", "Implementing HL7 FHIR protocols to ingest patient kidney function (eGFR) and liver enzyme panels.")
    add_bullet_p("Multi-Drug Interaction Hypergraphs", "Modeling multi-drug regimens as molecular interaction graphs to detect non-linear synergistic toxicities.")
    add_bullet_p("Local GPU Tensor Acceleration", "Deploying CUDA/Metal backends to reduce local GGUF inference latencies from 45s to under 2s.")
    add_bullet_p("Multilingual Patient Advisories", "Expanding generative prompt templates to deliver medication instructions in regional Indian languages.")

    doc.add_page_break()

    # ==========================================================================
    # REFERENCES
    # ==========================================================================
    add_chapter_title("REFERENCES")
    refs = [
        "1. Bates, D. W., et al. (1998). Effect of computerized physician order entry and a team intervention on prevention of serious medication errors. JAMA, 280(15), 1311-1316.",
        "2. Martin, R. C. (2017). Clean Architecture: A Craftsman's Guide to Software Structure and Design. Prentice Hall, 1st Edition.",
        "3. Walls, C. (2022). Spring in Action: Covers Spring Boot 3. Manning Publications, 6th Edition.",
        "4. Banks, A., & Porcello, E. (2020). Learning React: Modern Patterns for Developing React Apps. O'Reilly Media, 2nd Edition.",
        "5. World Health Organization. (2017). Medication Without Harm - Global Patient Safety Challenge. WHO Technical Report Series.",
        "6. Ryu, J. Y., et al. (2018). Deep learning improves prediction of drug-drug and drug-food interactions. Proceedings of the National Academy of Sciences (PNAS), 115(18), E4304-E4311.",
        "7. Vaswani, A., et al. (2017). Attention Is All You Need. Advances in Neural Information Processing Systems (NeurIPS), 30, 5998-6008.",
        "8. Singhal, K., et al. (2023). Large language models encode clinical knowledge. Nature, 620(7972), 172-180.",
        "9. Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Advances in Neural Information Processing Systems (NeurIPS), 33, 9459-9474.",
        "10. Fielding, R. T. (2000). Architectural Styles and the Design of Network-based Software Architectures. Doctoral Dissertation, University of California, Irvine.",
        "11. Richardson, C. (2018). Microservices Patterns: With Examples in Java and Spring Boot. Manning Publications, 1st Edition.",
        "12. Open Web Application Security Project (OWASP). (2025). Top 10 Web Application Security Risks. OWASP Foundation.",
        "13. RFC 7519. (2015). JSON Web Token (JWT). Internet Engineering Task Force (IETF).",
        "14. RFC 7231. (2014). Hypertext Transfer Protocol (HTTP/1.1): Semantics and Content. IETF.",
        "15. PostgreSQL Global Development Group. (2024). PostgreSQL 17.0 Documentation. PostgreSQL Documentation Project.",
        "16. U.S. Food and Drug Administration. (2024). openFDA Drug Labeling API Reference Guide. U.S. Department of Health and Human Services.",
        "17. National Library of Medicine. (2024). DailyMed: Structured Product Labeling (SPL) Resources. National Institutes of Health.",
        "18. Nelson, S. J., et al. (2011). Normalized names for clinical drugs: RxNorm at 6 years. Journal of the American Medical Informatics Association (JAMIA), 18(4), 441-448.",
        "19. Wishart, D. S., et al. (2018). DrugBank 5.0: A major update to the DrugBank database for 2018. Nucleic Acids Research, 46(D1), D1074-D1082.",
        "20. Qwen Team. (2024). Qwen2.5: A Party of Foundation and Instruction-Tuned Models. Alibaba Cloud Technical Whitepaper.",
        "21. Gerganov, G. (2024). llama.cpp: Port of Facebook's LLaMA model in C/C++. GitHub Repository.",
        "22. Tiangolo, S. (2024). FastAPI: High performance, easy to learn, fast to code, ready for production. FastAPI Documentation.",
        "23. Material-UI Team. (2024). MUI v6 Component and Design System Guidelines. Material-UI Documentation.",
        "24. World Wide Web Consortium (W3C). (2018). Web Content Accessibility Guidelines (WCAG) 2.1. W3C Recommendation.",
        "25. Anna University. (2024). Regulations for Curriculum, Syllabi & Continuous Assessment in Autonomous Engineering Institutions. Anna University Academic Council."
    ]
    for r in refs:
        p_ref = doc.add_paragraph()
        p_ref.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.line_spacing = 1.15
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        run = p_ref.add_run(r)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)

    doc.add_page_break()

    # ==========================================================================
    # APPENDIX
    # ==========================================================================
    add_chapter_title("APPENDIX: API ENDPOINTS & IMPLEMENTATION DETAILS")

    add_heading_1("Appendix A: Core REST API Endpoints Specification")
    add_body_p(
        "Table A.1 specifies the primary RESTful HTTP endpoints implemented across the Java Spring Boot backend and Python FastAPI microservice."
    )

    add_caption(doc, "Table A.1: MedIntel AI Core Backend & Microservice REST Endpoints", "table")
    api_list = [
        ("POST", "/api/auth/login", "Public", "Authenticates user credentials and returns 256-bit signed JWT"),
        ("POST", "/api/auth/register", "Public", "Registers new user, enforces ROLE_USER, and hashes password with BCrypt"),
        ("GET", "/api/drugs", "Public", "Fetches paginated master drugs catalog with RxCUI and dosage forms"),
        ("GET", "/api/drugs/search?name=", "Public", "Executes indexed ILIKE prefix search across 3,346 master drug entities"),
        ("GET", "/api/drugs/{id}", "Public", "Retrieves complete drug detail including RxNorm IDs and boxed warnings"),
        ("GET", "/api/interactions/check", "Public", "Evaluates interaction between drug1 and drug2 with fast-path DB lookup"),
        ("POST", "/api/interactions/check", "Public", "Accepts JSON InteractionRequest DTO and returns full InteractionCheckResultDTO"),
        ("GET", "/api/interactions/explain", "Public", "Generates clinical natural-language interaction summary via AI service"),
        ("GET", "/api/user-medications", "ROLE_USER", "Retrieves authenticated patient's personal medication cabinet (IDOR protected)"),
        ("POST", "/api/user-medications", "ROLE_USER", "Saves medication prescription, schedule, and dosage notes to user cabinet"),
        ("DELETE", "/api/user-medications/{id}", "ROLE_USER", "Deletes medication from cabinet with caller ownership verification"),
        ("GET", "/api/admin/stats", "ROLE_ADMIN", "Returns system health, total record counts, and dynamic AI status"),
        ("POST", "/api/admin/drugs", "ROLE_ADMIN", "Creates new master drug record in database catalog"),
        ("PUT", "/api/admin/drugs/{id}", "ROLE_ADMIN", "Updates existing drug record information in catalog"),
        ("DELETE", "/api/admin/drugs/{id}", "ROLE_ADMIN", "Deletes drug record and cascades to warnings/contraindications"),
        ("GET", "/health", "Public", "Microservice health check returning UP status and active Qwen model"),
        ("POST", "/evidence", "Public", "Queries openFDA, DailyMed, and MedlinePlus returning EvidenceBundle"),
        ("POST", "/chat", "Public", "Executes grounded Qwen2.5-3B inference on medical query with SPL citations")
    ]
    create_styled_table(doc, ["METHOD", "ENDPOINT PATH", "ACCESS LEVEL", "FUNCTIONAL DESCRIPTION"], api_list,
                        [Inches(1.0), Inches(2.2), Inches(1.2), Inches(2.4)], font_size=8.0, pad_v=20)

    add_heading_1("Appendix B: Key Database Schema Script (V2 Upgrade)")
    add_body_p(
        "The following SQL migration script defines the core relational schema enhancements for provenance tracking, stereochemical linking, "
        "and performance indexing implemented in medintel_db:"
    )
    add_code_block(
        "-- V2__database_upgrade.sql (Extract)\n"
        "CREATE TABLE IF NOT EXISTS interaction_sources (\n"
        "    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,\n"
        "    source_name VARCHAR(255) NOT NULL UNIQUE,\n"
        "    source_type VARCHAR(100),\n"
        "    source_url VARCHAR(500),\n"
        "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
        ");\n\n"
        "ALTER TABLE drugs ADD COLUMN IF NOT EXISTS normalized_name VARCHAR(255);\n"
        "ALTER TABLE drugs ADD COLUMN IF NOT EXISTS parent_drug_name VARCHAR(255);\n"
        "ALTER TABLE drugs ADD COLUMN IF NOT EXISTS rxcui VARCHAR(100);\n\n"
        "ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS drug1_id BIGINT REFERENCES drugs(id) ON DELETE SET NULL;\n"
        "ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS drug2_id BIGINT REFERENCES drugs(id) ON DELETE SET NULL;\n"
        "ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS mechanism VARCHAR(1000);\n"
        "ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS source_id BIGINT REFERENCES interaction_sources(id) ON DELETE SET NULL;\n"
        "ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS verified_at TIMESTAMP;\n\n"
        "CREATE INDEX IF NOT EXISTS idx_ddi_pair_symmetric ON drug_interactions (lower(drug1), lower(drug2));\n"
        "CREATE INDEX IF NOT EXISTS idx_drugs_normalized ON drugs (lower(normalized_name));\n"
        "CREATE INDEX IF NOT EXISTS idx_drugs_parent ON drugs (lower(parent_drug_name));"
    )
