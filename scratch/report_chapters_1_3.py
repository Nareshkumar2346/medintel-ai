import os
import docx
from docx.shared import Inches, Pt
from report_docx_builder_helpers import (
    create_styled_table,
    add_caption,
    add_figure
)

def build_chapters_1_to_3(doc, add_chapter_title, add_heading_1, add_heading_2, add_body_p, add_bullet_p):
    # ==========================================================================
    # CHAPTER 1  INTRODUCTION
    # ==========================================================================
    add_chapter_title("CHAPTER 1\nINTRODUCTION")

    add_heading_1("1.1 Introduction to Artificial Intelligence in Healthcare")
    add_body_p(
        "The contemporary healthcare ecosystem is experiencing an unprecedented structural transformation driven by the rapid "
        "advancement and clinical integration of Artificial Intelligence (AI) and Machine Learning (ML) technologies. Modern medical "
        "environments, outpatient clinics, and hospital pharmacies face an overwhelming volume of pharmacological data. The exponential "
        "growth in pharmaceutical research has introduced thousands of novel chemical entities, multi-target active ingredients, and complex "
        "biologics into everyday medical practice. Consequently, clinical practitioners and patients are required to process multi-factorial "
        "clinical variables, including complex patient histories, multi-drug regimens, chronic comorbidities, and age-related metabolic shifts, "
        "within severe operational time constraints."
    )
    add_body_p(
        "Artificial Intelligence serves as an indispensable computational augment to human cognitive capabilities in healthcare. By combining "
        "deterministic clinical rules with modern statistical machine learning and Natural Language Processing (NLP), intelligent clinical decision "
        "support systems can parse complex pharmacological mechanisms, interpret unstructured prescribing inserts, and identify adverse "
        "outcomes before medication administration occurs. When engineered with clinical provenance and rigorous validation, AI systems reduce "
        "diagnostic discrepancies, optimize medication regimens, and significantly mitigate preventable medical errors."
    )

    add_heading_1("1.2 Drug-Drug Interactions and Their Clinical Significance")
    add_body_p(
        "A Drug-Drug Interaction (DDI) occurs when the pharmacological activity, therapeutic efficacy, or physiological toxicity of a given medication "
        "is altered by the concomitant or prior administration of another drug, botanical product, or dietary supplement. In clinical pharmacology, "
        "DDIs are broadly categorized into pharmacokinetic and pharmacodynamic interactions:"
    )
    add_bullet_p(
        "Pharmacokinetic Interactions",
        "Occur when one drug alters the Absorption, Distribution, Metabolism, or Excretion (ADME) profile of another agent. A frequent mechanism "
        "involves the inhibition or induction of the hepatic Cytochrome P450 (CYP450) enzymatic superfamily (e.g., CYP3A4, CYP2D6, CYP2C9). For example, "
        "inhibition of CYP2C9 by Fluconazole markedly decreases the metabolic clearance of S-warfarin, precipitating dangerous plasma accumulation "
        "and elevating hemorrhage risks."
    )
    add_bullet_p(
        "Pharmacodynamic Interactions",
        "Occur when two concurrent drugs exhibit additive, synergistic, or antagonistic physiological effects at identical or related biological receptors "
        "without altering plasma concentrations. A classic clinical manifestation is the concurrent administration of Aspirin (an antiplatelet agent) "
        "and Warfarin (an anticoagulant), where independent mechanisms converge to multiply gastrointestinal bleeding hazards."
    )

    add_figure(
        doc,
        "scratch/figures/fig1_1_ade_pathway.png",
        "Figure 1.1: Clinical Adverse Drug Event (ADE) Cascade and Computational Interventions",
        "Illustration of the clinical pathway leading from polypharmacy to adverse outcomes, highlighting computational interception points.",
        width_in=5.8
    )

    add_heading_1("1.3 Existing Challenges in Medication Safety")
    add_body_p(
        "Despite decades of digital health records adoption, preventable medication errors remain a primary cause of patient harm globally. "
        "The World Health Organization (WHO) estimates that avoidable medication-related harm accounts for billions of dollars in excess healthcare "
        "costs annually. In clinical practice, several systemic challenges undermine medication safety:"
    )
    add_bullet_p(
        "Severe Alert Fatigue",
        "Traditional electronic health record systems rely on unranked rule tables that trigger repetitive warnings for minor or theoretical interactions. "
        "Clinicians routinely override over 90% of automated alerts, frequently dismissing critical, life-threatening warnings amidst the noise."
    )
    add_bullet_p(
        "Stale and Isolated Relational Tables",
        "Commercial pharmacy software operates on closed relational databases that are updated only on periodic release cycles, leaving new FDA "
        "boxed warnings, post-marketing recalls, and revised contraindications absent from live prescribing workflows."
    )
    add_bullet_p(
        "Uncontrolled Generative AI Hallucinations",
        "While modern consumers and providers increasingly consult general-purpose cloud LLMs (such as commercial chatbots), these models "
        "routinely hallucinate non-existent pharmacological mechanisms, lack verifiable medical literature citations, and violate patient confidentiality."
    )

    add_heading_1("1.4 Problem Statement")
    add_body_p(
        "Existing medication safety tools exhibit a fundamental dichotomy: legacy clinical systems are deterministic but rigid, uncontextualized, "
        "and siloed from real-time medical updates; conversely, consumer generative AI systems provide fluent explanations but suffer from factual "
        "hallucinations, non-verifiable claims, and cloud privacy leakage. There is an urgent, unresolved engineering imperative for an integrated, "
        "evidence-grounded decision support platform that combines deterministic database lookups with dynamic external evidence retrieval and "
        "a locally executing, privacy-preserving machine learning model capable of generating verifiable, source-cited clinical recommendations."
    )

    add_heading_1("1.5 Objectives of MedIntel AI")
    add_body_p(
        "The primary engineering objective of this project is to develop and empirically validate MedIntel AI, an intelligent, multi-tier clinical "
        "decision support platform for drug-drug interaction detection. The specific measurable objectives are:"
    )
    add_bullet_p(
        "Objective 1: Multi-Tier Architectural Integration",
        "To engineer an enterprise full-stack architecture comprising a React 19 single-page application, a Spring Boot 4 REST API, a PostgreSQL 17/18 "
        "database, and an asynchronous Python FastAPI microservice."
    )
    add_bullet_p(
        "Objective 2: High-Performance Interaction Screening",
        "To establish an indexed relational database housing over 3,300 master drugs and 29,000 verified clinical interaction pairs, achieving "
        "sub-10ms deterministic lookup latencies."
    )
    add_bullet_p(
        "Objective 3: Real-Time External Evidence Ingestion",
        "To implement an automated retrieval pipeline dynamically gathering official Structured Product Labeling (SPL) from the FDA, DailyMed, "
        "and MedlinePlus Connect with in-memory LRU caching."
    )
    add_bullet_p(
        "Objective 4: Privacy-Preserving Local AI Reasoning",
        "To deploy a 4-bit quantized Qwen2.5-3B-Instruct model executing locally on CPU via GGUF format, synthesizing structured clinical guidance "
        "with zero patient data leakage to external clouds."
    )
    add_bullet_p(
        "Objective 5: Stereochemical and Enantiomer Precision",
        "To eliminate false interaction alarms through algorithmic parent-drug normalization and stereochemical enantiomer resolution (e.g. R- and S-warfarin)."
    )

    add_heading_1("1.6 Scope of the Project")
    add_body_p(
        "The functional scope of MedIntel AI encompasses clinical decision support for outpatients, clinical pharmacists, and healthcare students. "
        "The system evaluates binary and multi-drug regimens, resolves brand and generic nomenclature, visualizes interaction mechanisms, parses "
        "FDA boxed warnings, and maintains personalized patient medication cabinets. Crucially, the platform operates strictly as an educational and "
        "prescribing advisory tool; it explicitly disclaims autonomous diagnostic or prescribing authority, ensuring compliance with medical software standards."
    )

    add_heading_1("1.7 Proposed System Overview")
    add_body_p(
        "MedIntel AI bridges deterministic pharmacology and generative machine learning through a dual-engine architecture. When a user queries a "
        "drug pair, the system immediately executes an indexed PostgreSQL fast-path lookup to determine clinical severity and mechanism. Simultaneously, "
        "the Python AI microservice queries official FDA and DailyMed endpoints, parses active SPL XML trees, populates an in-memory LRU cache, and "
        "injects the assembled evidence into the prompt template of the local Qwen2.5-3B model. The resulting synthesized evaluation card combines "
        "instant deterministic severity classification with deep, verifiable, source-cited natural language rationale."
    )

    add_heading_1("1.8 Tools and Technologies Used")
    add_body_p(
        "The platform is developed utilizing modern open-source software engineering technologies:"
    )
    add_bullet_p("Frontend Client", "React 19, Vite 7 build toolchain, Material-UI 9 (@mui/material), Axios HTTP client, React Router 7.")
    add_bullet_p("Backend Services", "Java 21 LTS, Spring Boot 4, Spring Security 6, Spring Data JPA, Hibernate 6, Maven 3.9.")
    add_bullet_p("Database Persistence", "PostgreSQL 17/18 Community Server, Flyway migration engine, B-Tree indexes, HikariCP connection pooling.")
    add_bullet_p("AI & Machine Learning", "Python 3.12, FastAPI ASGI, llama-cpp-python, Qwen2.5-3B-Instruct (Q4_K_M GGUF), Hugging Face Hub.")
    add_bullet_p("External Medical APIs", "openFDA Drug Labeling REST API, DailyMed SPL Web Services (NLM), MedlinePlus Connect XML API.")
    add_bullet_p("Security & Cryptography", "Stateless JSON Web Tokens (JWT) with HMAC-SHA256 signatures, BCrypt password hashing (work factor 10).")

    add_figure(
        doc,
        "scratch/figures/fig2_1_ai_evolution.png",
        "Figure 1.2: Agile Full-Stack & Machine Learning Delivery Lifecycle",
        "Evolutionary continuum of medication safety systems from static rule tables to cloud LLMs and grounded hybrid architectures.",
        width_in=5.8
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 2  LITERATURE SURVEY AND BACKGROUND
    # ==========================================================================
    add_chapter_title("CHAPTER 2\nLITERATURE SURVEY AND BACKGROUND")

    add_heading_1("2.1 Drug-Drug Interaction Detection Systems")
    add_body_p(
        "The computational detection of drug-drug interactions has historically evolved alongside hospital informatics and clinical pharmacology. "
        "Early computerized physician order entry (CPOE) systems relied on hard-coded boolean logic tables cross-referencing active ingredient strings. "
        "Bates et al. (1998) established that while basic interaction screening prevents overt medication errors, legacy systems lack dosage-awareness "
        "and patient-specific context, causing clinicians to override upwards of 95% of generated alerts."
    )
    add_body_p(
        "In modern clinical practice, cytochrome P450 (CYP450) enzymatic metabolism forms the foundation of pharmacokinetic interaction prediction. "
        "Table 2.1 catalogs the primary CYP enzymatic isoforms involved in clinically significant DDIs."
    )

    add_caption(doc, "Table 2.1: Comparative Analysis of Cytochrome P450 Enzymatic Isoforms in DDIs", "table")
    cyp_data = [
        ("CYP3A4", "50% - 60%", "Ketoconazole, Clarithromycin", "Rifampin, St. John's Wort", "Statins, Macrolides, Calcium Blockers"),
        ("CYP2D6", "20% - 25%", "Fluoxetine, Paroxetine, Quinidine", "Dexamethasone (Weak)", "Beta-Blockers, SSRIs, Opioids (Codeine)"),
        ("CYP2C9", "10% - 15%", "Fluconazole, Amiodarone", "Rifampin, Carbamazepine", "Warfarin (S-enantiomer), NSAIDs, Sulfonylureas"),
        ("CYP1A2", "5% - 8%", "Ciprofloxacin, Fluvoxamine", "Tobacco Smoke, Omeprazole", "Theophylline, Clozapine, Caffeine"),
        ("CYP2C19", "5% - 8%", "Omeprazole, Esomeprazole", "Rifampin, Efavirenz", "Clopidogrel (Prodrug activation), Diazepam")
    ]
    create_styled_table(doc, ["ENZYME ISOFORM", "METABOLIC SHARE", "POTENT INHIBITORS", "POTENT INDUCERS", "VULNERABLE SUBSTRATES"], cyp_data,
                        [Inches(1.1), Inches(1.1), Inches(1.4), Inches(1.4), Inches(1.8)], font_size=8.5, pad_v=30)

    add_heading_1("2.2 Machine Learning Applications in Drug Safety")
    add_body_p(
        "To transcend static rule tables, researchers have applied supervised machine learning algorithms to predict uncharacterized drug interactions. "
        "Graph Neural Networks (GNNs) and chemical molecular fingerprint modeling (such as Morgan circular fingerprints and SMILES representations) "
        "have demonstrated remarkable capacity to infer latent biophysical binding affinities (Ryu et al., 2018). However, deep molecular models "
        "operate as computational 'black boxes', unable to provide human-readable clinical rationale, dosage guidance, or actionable monitoring protocols."
    )

    add_heading_1("2.3 Deep Learning and NLP in Healthcare")
    add_body_p(
        "The introduction of Transformer-based architectures (Vaswani et al., 2017) and Large Language Models (LLMs) has opened new frontiers "
        "in clinical natural language processing. Models trained on extensive biomedical corpora (such as BioBERT and PubMedBERT) excel at named entity "
        "recognition (NER) and relation extraction across biomedical literature. Nevertheless, when general-purpose conversational LLMs are tasked "
        "with clinical decision support, their probabilistic autoregressive generation introduces severe risks of hallucinated drug interactions "
        "and fabricated clinical citations (Singhal et al., 2023)."
    )

    add_heading_1("2.4 Drug Knowledge Bases and Structured Medical Data")
    add_body_p(
        "Authoritative biomedical knowledge bases provide the structured ground-truth necessary to constrain machine learning reasoning. "
        "The National Library of Medicine (NLM) maintains RxNorm, which normalizes clinical drug formulations to unique Concept Unique Identifiers (RxCUIs). "
        "Similarly, the World Health Organization enforces the Anatomical Therapeutic Chemical (ATC) classification, organizing medications into "
        "a five-level hierarchical tree based on organ systems and therapeutic properties. Crucially, the U.S. FDA publishes structured product "
        "labeling via openFDA and DailyMed, providing machine-readable access to legal prescribing information and boxed warnings."
    )

    add_heading_1("2.5 Existing Systems and Their Limitations")
    add_body_p(
        "Commercial drug interaction tools (such as Lexicomp, Epocrates, and Micromedex) offer comprehensive clinical coverage but operate as "
        "proprietary, subscription-restricted software disconnected from open web evidence. Conversely, free consumer health websites present "
        "generic warnings cluttered with commercial advertisements. Neither paradigm leverages local, privacy-preserving generative AI to synthesize "
        "tailored, multi-source explanations on demand."
    )

    add_heading_1("2.6 Research Gap and Proposed Contribution")
    add_body_p(
        "The literature reveals four decisive engineering research gaps: (1) the absence of a unified platform coupling sub-10ms relational database "
        "lookups with live external medical evidence retrieval; (2) the lack of automated stereochemical enantiomer disambiguation in interaction engines; "
        "(3) the privacy hazards of sending sensitive patient medication queries to cloud LLM APIs; and (4) the absence of open-source clinical "
        "decision support software adhering to modern web usability and accessibility standards (WCAG 2.1 AA). MedIntel AI directly addresses and resolves "
        "each of these gaps through its hybrid architecture."
    )

    add_figure(
        doc,
        "scratch/figures/fig2_1_ai_evolution.png",
        "Figure 2.1: Architectural Comparison of Static Lookup Tables vs Pure Cloud LLMs vs Grounded Hybrid AI",
        "Systemic trade-off matrix illustrating accuracy, latency, provenance, and privacy across medication intelligence paradigms.",
        width_in=5.8
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 3  SYSTEM ARCHITECTURE AND CORE SUBSYSTEMS
    # ==========================================================================
    add_chapter_title("CHAPTER 3\nSYSTEM ARCHITECTURE AND CORE SUBSYSTEMS")

    add_heading_1("3.1 Overall System Architecture")
    add_body_p(
        "MedIntel AI is engineered in strict compliance with multi-tier enterprise architecture patterns. The system is partitioned into four "
        "decoupled tiers: (1) Client Presentation Tier (React 19 SPA); (2) Application & Business Logic Tier (Java 21 Spring Boot 4 REST API); "
        "(3) AI Microservice Tier (Python FastAPI with local Qwen2.5-3B LLM); and (4) Data Persistence Tier (PostgreSQL 17/18). This layered "
        "decomposition ensures clean separation of concerns, high horizontal scalability, and resilient fault isolation."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_1_system_architecture.png",
        "Figure 3.1: Overall MedIntel AI Multi-Tier Enterprise Architecture",
        "Comprehensive architectural schematic depicting client interfaces, Spring Boot security, PostgreSQL storage, and FastAPI AI pipelines.",
        width_in=5.8
    )

    add_heading_1("3.2 Frontend Architecture")
    add_body_p(
        "The frontend application is structured as a modular React 19 single-page application built using Vite 7. The presentation layer features: "
        "(1) a responsive AppShell layout with collapsible navigation and persistent theme toggle (light/dark mode); (2) dedicated page modules "
        "for Drug Search, Interaction Checker, AI Assistant, Patient Medication Cabinet, and Admin Portals; and (3) Axios HTTP clients equipped with "
        "interceptors that automatically append the JWT Authorization header on outbound requests and handle session expiration."
    )

    add_heading_1("3.3 Java Spring Boot Backend Architecture")
    add_body_p(
        "The backend service is structured following the concentric Clean Architecture pattern. Inbound HTTP requests are filtered through "
        "SecurityConfig and JwtAuthenticationFilter before reaching REST controllers (DrugController, DrugInteractionController, UserController). "
        "Controllers delegate to transactional service classes (DrugInteractionService, AIService, UserService), which orchestrate business logic "
        "and interact with the PostgreSQL database through Spring Data JPA repositories."
    )

    add_heading_1("3.4 Python AI Microservice Architecture")
    add_body_p(
        "The AI microservice operates as a standalone Python FastAPI service. The service encapsulates: (1) MedicalEvidenceRetriever, which "
        "concurrently scrapes openFDA, DailyMed SPL, and MedlinePlus endpoints; (2) an in-memory thread-safe LRU cache storing up to 500 evidence "
        "bundles with a 900-second TTL; and (3) a local quantized LLM runner (llama-cpp-python) executing the Qwen2.5-3B-Instruct model on CPU."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_2_data_flow_dfd.png",
        "Figure 3.2: Level-1 Data Flow Diagram (DFD) for Drug Interaction Safety Checking",
        "Data flow diagram tracing request ingestion, stereochemical checks, database verification, evidence scraping, and client rendering.",
        width_in=5.8
    )

    add_heading_1("3.5 REST API Communication")
    add_body_p(
        "Inter-service and client-server communication is governed by strict RESTful protocols. Table 3.2 catalogs the primary communication "
        "contracts across architectural tiers."
    )

    add_caption(doc, "Table 3.2: REST API Communication Contracts Across Architectural Tiers", "table")
    api_contracts = [
        ("POST /api/auth/login", "React -> Spring Boot", "JSON (Credentials)", "JWT Token & User Profile", "Public Endpoint"),
        ("POST /api/interactions/check", "React -> Spring Boot", "JSON (drug1, drug2)", "InteractionCheckResultDTO", "Public Fast-Path"),
        ("POST /api/ai/interaction/evidence", "Spring Boot -> FastAPI", "JSON (drug1, drug2)", "EvidenceBundle (SPL JSON)", "Internal Service Bus"),
        ("POST /api/ai/chat", "React -> FastAPI", "JSON (Query, Context)", "GroundedResponseDTO", "Public AI Gateway"),
        ("GET /api/user-medications", "React -> Spring Boot", "Bearer JWT Header", "List<UserMedicationDTO>", "Protected (ROLE_USER)")
    ]
    create_styled_table(doc, ["API CONTRACT", "COMMUNICATION BUS", "PAYLOAD INPUT", "RESPONSE ENVELOPE", "SECURITY SCOPE"], api_contracts,
                        [Inches(1.8), Inches(1.3), Inches(1.2), Inches(1.3), Inches(1.2)], font_size=8.5, pad_v=28)

    add_heading_1("3.6 Drug Interaction Detection Workflow")
    add_body_p(
        "When an interaction check request is initiated, the DrugInteractionService executes a multi-stage evaluation pipeline: "
        "(1) Normalization: Case-insensitive trimming and mapping to normalized generic names; (2) Stereochemistry Evaluation: Identifies if the "
        "pair represents enantiomers or identical active moieties (e.g. R- and S-warfarin), returning SAME_DRUG_ENANTIOMER; (3) Database Fast-Path: "
        "Executes a symmetric indexed query across 29,939 verified records in under 10ms; and (4) Evidence Enrichment: Asynchronously queries the "
        "AI microservice to retrieve external FDA boxed warnings and clinical rationale."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_4_ddi_workflow.png",
        "Figure 3.4: Dual-Engine Stereochemistry-Aware Interaction Checking Flowchart",
        "Decision logic flowchart detailing input sanitization, enantiomer matching, B-Tree lookups, and asynchronous AI synthesis.",
        width_in=5.8
    )

    add_heading_1("3.7 Machine Learning Prediction Workflow")
    add_body_p(
        "For complex natural language queries or uncataloged drug pairs, the AI service invokes the grounded Qwen2.5-3B inference pipeline. "
        "The MedicalEvidenceRetriever fetches relevant labeling sections (Boxed Warnings, Contraindications, Drug Interactions) from openFDA "
        "and DailyMed. These verified clinical excerpts are injected into a structured system prompt, constraining the language model to generate "
        "factual explanations with active hyperlinks to official government drug labels."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_5_evidence_retrieval_ai.png",
        "Figure 3.5: Multi-Source Medical Evidence Retrieval & Local LLM Prompt Grounding Pipeline",
        "Retrieval-Augmented Generation pipeline illustrating real-time web scraping, LRU caching, and prompt context injection into local Qwen2.5.",
        width_in=5.8
    )

    add_heading_1("3.8 Authentication and Authorization")
    add_body_p(
        "User security is enforced via stateless JSON Web Tokens (JWT) signed using HMAC-SHA256 with a 256-bit cryptographically secure key. "
        "Passwords are salt-hashed using BCrypt with a work factor of 10. Table 3.1 illustrates the Role-Based Access Control (RBAC) permission matrix."
    )

    add_caption(doc, "Table 3.1: MedIntel AI Role-Based Access Control (RBAC) Permission Matrix", "table")
    rbac_data = [
        ("PUBLIC (Anonymous)", "Search Catalog, View Drug Details", "Evaluate Interactions (Fast-Path)", "Ask AI Medication Questions", "Read-Only (No Mutations)"),
        ("ROLE_USER (Patient)", "Full Catalog Access", "Personal Medication Cabinet (CRUD)", "View Prescription Schedules", "User Data Isolated (IDOR Guard)"),
        ("ROLE_ADMIN (Administrator)", "Master Drug Catalog (Create/Edit)", "Manage Interaction Database", "Inspect Audit Trail Logs", "System Health & User Management")
    ]
    create_styled_table(doc, ["ROLE PERSONA", "DRUG CATALOG PERMISSIONS", "INTERACTION CHECKER", "AI ASSISTANT & CABINET", "ADMINISTRATIVE ACCESS"], rbac_data,
                        [Inches(1.4), Inches(1.4), Inches(1.4), Inches(1.4), Inches(1.2)], font_size=8.5, pad_v=28)

    add_figure(
        doc,
        "scratch/figures/fig3_6_jwt_rbac.png",
        "Figure 3.6: JWT Stateless Authentication & Role-Based Access Control (RBAC) Flowchart",
        "Authentication lifecycle showing BCrypt verification, 256-bit token signing, request filtering, and role-based endpoint authorization.",
        width_in=5.8
    )

    add_heading_1("3.9 User Workflow and System Modules")
    add_body_p(
        "The end-to-end user interaction sequence spans browser client events, Spring Boot dispatching, PostgreSQL queries, and asynchronous "
        "AI grounding. Figure 3.7 details the execution sequence diagram for a complete clinical interaction check request, while Figure 3.8 "
        "presents the physical and logical deployment architecture across development ports."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_8_sequence_diagram.png",
        "Figure 3.7: End-to-End Interaction Request Sequence Diagram",
        "UML sequence diagram illustrating synchronous database verification and asynchronous AI evidence enrichment across system actors.",
        width_in=5.8
    )

    add_figure(
        doc,
        "scratch/figures/fig3_9_deployment_architecture.png",
        "Figure 3.8: Physical and Logical Deployment Topography Across Container Runtimes",
        "Topography diagram mapping frontend (port 5174), backend (port 8081), database (port 5432), and AI service (port 8000) runtimes.",
        width_in=5.8
    )

    doc.add_page_break()
