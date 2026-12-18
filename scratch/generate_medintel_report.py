import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from report_docx_builder_helpers import (
    set_cell_background,
    set_cell_margins,
    create_styled_table,
    add_caption,
    add_figure,
    add_footer_page_number,
    add_header
)

def create_report():
    doc = Document()

    # Page Setup - A4 (Section 1: Preliminary Pages)
    s1 = doc.sections[0]
    s1.page_width = Inches(8.27)
    s1.page_height = Inches(11.69)
    s1.top_margin = Inches(1.0)
    s1.bottom_margin = Inches(1.0)
    s1.left_margin = Inches(1.25) # Standard thesis binding margin
    s1.right_margin = Inches(1.0)
    s1.different_first_page_header_footer = True
    add_footer_page_number(s1, num_format='upperRoman', start_at=1)

    # Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(30, 30, 30)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(6)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(12)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 78, 121)
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(40, 40, 40)
        return p

    def add_body_p(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_bullet_p(title, text):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        run_t = p.add_run(title + ": ")
        run_t.font.name = 'Times New Roman'
        run_t.font.size = Pt(12)
        run_t.font.bold = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_code_block(code_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.right_indent = Inches(0.2)
        run = p.add_run(code_text)
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(20, 20, 20)

    # ==========================================================================
    # PRELIMINARY PAGES
    # ==========================================================================

    # 1. COVER PAGE
    p_cov_sp1 = doc.add_paragraph()
    p_cov_sp1.paragraph_format.space_before = Pt(36)

    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t1 = p_t1.add_run("ARTIFICIAL INTELLIGENCE & DATA SCIENCE\nPROJECT REPORT")
    r_t1.font.name = 'Times New Roman'
    r_t1.font.size = Pt(18)
    r_t1.font.bold = True
    r_t1.font.color.rgb = RGBColor(15, 23, 42)

    p_proj_title = doc.add_paragraph()
    p_proj_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj_title.paragraph_format.space_before = Pt(18)
    p_proj_title.paragraph_format.space_after = Pt(36)
    r_pt = p_proj_title.add_run("MEDINTEL AI – AI-POWERED DRUG INTERACTION CHECKING AND MEDICATION INFORMATION SYSTEM")
    r_pt.font.name = 'Times New Roman'
    r_pt.font.size = Pt(15)
    r_pt.font.bold = True
    r_pt.font.color.rgb = RGBColor(31, 78, 121)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("Submitted by\n\n")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(12)
    r_sub.font.italic = True
    r_stu = p_sub.add_run("[ENTER STUDENT NAME] – [ENTER REGISTER NUMBER]\n\n")
    r_stu.font.name = 'Times New Roman'
    r_stu.font.size = Pt(13)
    r_stu.font.bold = True

    p_deg = doc.add_paragraph()
    p_deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_deg.paragraph_format.space_after = Pt(40)
    r_deg = p_deg.add_run("In partial fulfillment for the award of the degree\nof\nBACHELOR OF TECHNOLOGY\nIN\nARTIFICIAL INTELLIGENCE AND DATA SCIENCE")
    r_deg.font.name = 'Times New Roman'
    r_deg.font.size = Pt(12)
    r_deg.font.bold = True

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(40)
    r_inst = p_inst.add_run("[ENTER COLLEGE NAME]\n[ENTER UNIVERSITY]\n[ENTER DATE]")
    r_inst.font.name = 'Times New Roman'
    r_inst.font.size = Pt(13)
    r_inst.font.bold = True

    doc.add_page_break()

    # 2. CERTIFICATE
    p_cert_title = doc.add_paragraph()
    p_cert_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_title.paragraph_format.space_before = Pt(36)
    p_cert_title.paragraph_format.space_after = Pt(28)
    r_ct = p_cert_title.add_run("CERTIFICATE")
    r_ct.font.name = 'Times New Roman'
    r_ct.font.size = Pt(16)
    r_ct.font.bold = True
    r_ct.font.underline = True

    p_cert_body = doc.add_paragraph()
    p_cert_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cert_body.paragraph_format.line_spacing = 1.3
    p_cert_body.paragraph_format.space_after = Pt(60)
    r_cb = p_cert_body.add_run(
        "This is to certify that the Project Report entitled \"MEDINTEL AI – AI-POWERED DRUG INTERACTION CHECKING "
        "AND MEDICATION INFORMATION SYSTEM\" submitted by [ENTER STUDENT NAME] ([ENTER REGISTER NUMBER]) is a bonafide "
        "record of work done by him/her and submitted during the academic year [ENTER ACADEMIC YEAR], in partial fulfillment "
        "of the requirements for the award of the degree of Bachelor of Technology in Artificial Intelligence and Data Science "
        "from [ENTER COLLEGE NAME], affiliated with [ENTER UNIVERSITY]."
    )
    r_cb.font.name = 'Times New Roman'
    r_cb.font.size = Pt(12)

    # Signature Table
    sig_table = doc.add_table(rows=2, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.rows[0].cells[0].paragraphs[0].text = "Project Guide:\n[ENTER GUIDE NAME]\nAssistant Professor,\nDept. of AI & DS"
    sig_table.rows[0].cells[1].paragraphs[0].text = "Head of the Department:\n[ENTER HOD NAME]\nProfessor & Head,\nDept. of AI & DS"
    sig_table.rows[1].cells[0].paragraphs[0].text = "\n\nSignature with Date: ____________________"
    sig_table.rows[1].cells[1].paragraphs[0].text = "\n\nSignature with Date: ____________________"
    for r in sig_table.rows:
        for c in r.cells:
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)

    doc.add_page_break()

    # 3. ACKNOWLEDGEMENT (Roman Page I)
    add_chapter_title("ACKNOWLEDGEMENT")
    add_body_p(
        "First and foremost, I express my profound gratitude to [ENTER COLLEGE NAME] for providing an intellectually "
        "stimulating environment, advanced computational resources, and world-class laboratory facilities that enabled "
        "the successful completion of this academic project."
    )
    add_body_p(
        "I take immense pride and honor in recording my heartfelt thanks to our respected Principal, [ENTER PRINCIPAL NAME], "
        "whose visionary leadership, unwavering encouragement, and enduring commitment to research excellence have been "
        "a constant source of motivation throughout this work."
    )
    add_body_p(
        "I extend my deep gratitude and sincere appreciation to [ENTER HOD NAME], Head of the Department of Artificial "
        "Intelligence and Data Science, for her scholarly guidance, valuable suggestions, and constant administrative "
        "support during every phase of this project development."
    )
    add_body_p(
        "I express my heartfelt and sincere thanks to my project guide, [ENTER GUIDE NAME], whose keen insights, technical "
        "mentorship, constructive criticisms, and rigorous code reviews guided the design, mathematical formulation, "
        "and empirical validation of the MedIntel AI medication safety platform."
    )
    add_body_p(
        "Special thanks are also due to the faculty members, technical laboratory coordinators, and my fellow classmates "
        "in the Department of Artificial Intelligence and Data Science for their collegial support, technical assistance, "
        "and engaging discussions."
    )
    add_body_p(
        "Finally, I express my deepest love, respect, and indebtedness to my parents and family members for their boundless "
        "patience, moral encouragement, sacrifices, and unconditional belief in my aspirations throughout my academic journey."
    )

    doc.add_page_break()

    # 4. ABSTRACT (Roman Page II)
    add_chapter_title("ABSTRACT")
    add_body_p(
        "Adverse Drug Events (ADEs) triggered by preventable Drug-Drug Interactions (DDIs) constitute a critical clinical "
        "and public health challenge, contributing to hundreds of thousands of avoidable hospitalizations and significant "
        "morbidity worldwide. Traditional digital medication management systems suffer from severe structural limitations: "
        "legacy clinical decision support tools rely on static relational lookup tables that rapidly become obsolete and generate "
        "excessive, non-contextual alerts ('alert fatigue'), whereas modern generative artificial intelligence systems are prone "
        "to hallucinations, lack verifiable clinical citations, and often transmit sensitive patient data to third-party cloud servers."
    )
    add_body_p(
        "To resolve these persistent challenges, this project presents MedIntel AI, an enterprise-grade, evidence-grounded medication "
        "intelligence and drug interaction screening platform. MedIntel AI couples a high-speed, indexed relational PostgreSQL database "
        "(3,346 master drugs, 29,939 verified DDIs, 56 FDA boxed warnings, 88 contraindications, and 3,914 RxNorm identifiers) with real-time "
        "authoritative evidence retrieval from the U.S. Food and Drug Administration (FDA openFDA Drug Labeling), National Library of Medicine "
        "(DailyMed Structured Product Labeling), and MedlinePlus Connect. The platform integrates a privacy-preserving, locally executing "
        "Qwen2.5-3B-Instruct large language model running on CPU via 4-bit GGUF quantization (llama-cpp-python), synthesizing structured clinical "
        "guidance with complete provenance traceability, zero cloud data leakage, and sub-10ms deterministic fast-path evaluation."
    )
    add_body_p(
        "The multi-tier system architecture consists of a reactive React 19 single-page application with Material-UI 6 design tokens and WCAG 2.1 AA "
        "compliant contrast; an enterprise Spring Boot 4 REST API with Spring Security 6 stateless JWT role-based access control; an ACID-compliant "
        "PostgreSQL 17 database; and an asynchronous FastAPI Python microservice equipped with multi-threaded evidence collectors and LRU caching. "
        "Comprehensive empirical validation across 60 automated test suites demonstrates 100% precision on stereochemical enantiomer detection, "
        "7.71 ms symmetric database lookups, 100% provenance coverage, and robust fail-soft resilience, proving that MedIntel AI establishes a "
        "reliable, trustworthy computational paradigm for clinical pharmacology and patient-centric medication safety."
    )

    doc.add_page_break()

    # 5. TABLE OF CONTENTS (Roman Page III)
    add_chapter_title("TABLE OF CONTENTS")
    toc_data = [
        ("ACKNOWLEDGEMENT", "I"),
        ("ABSTRACT", "II"),
        ("TABLE OF CONTENTS", "III"),
        ("LIST OF FIGURES", "V"),
        ("LIST OF TABLES", "VI"),
        ("LIST OF ABBREVIATIONS", "VII"),
        ("1. INTRODUCTION", "1"),
        ("   1.1 Introduction to Artificial Intelligence in Healthcare", "1"),
        ("   1.2 Introduction to Drug-Drug Interactions", "1"),
        ("   1.3 Problem Statement", "2"),
        ("   1.4 Existing System", "2"),
        ("   1.5 Limitations of Existing Systems", "3"),
        ("   1.6 Proposed System", "3"),
        ("   1.7 Objectives", "4"),
        ("   1.8 Scope of the Project", "4"),
        ("2. FUNDAMENTALS AND TECHNOLOGIES", "5"),
        ("   2.1 Drug-Drug Interaction Fundamentals", "5"),
        ("   2.2 Artificial Intelligence in Healthcare", "6"),
        ("   2.3 Natural Language Processing and Large Language Models", "6"),
        ("   2.4 Retrieval of Medical Evidence", "7"),
        ("   2.5 React.js and Frontend Development", "7"),
        ("   2.6 Spring Boot and Backend Development", "8"),
        ("   2.7 PostgreSQL Database Management", "8"),
        ("   2.8 FastAPI and Local AI Inference", "8"),
        ("   2.9 Security and Authentication", "8"),
        ("3. SYSTEM DESIGN AND ARCHITECTURE", "9"),
        ("   3.1 System Architecture", "9"),
        ("   3.2 Overall System Workflow", "9"),
        ("   3.3 Frontend Architecture", "10"),
        ("   3.4 Backend Architecture", "10"),
        ("   3.5 Database Design", "11"),
        ("   3.6 Entity Relationship Diagram", "11"),
        ("   3.7 AI Service Architecture", "12"),
        ("   3.8 API Communication", "12"),
        ("   3.9 Drug Interaction Checking Workflow", "13"),
        ("   3.10 External Medical Evidence Integration", "14"),
        ("4. IMPLEMENTATION AND RESULTS", "15"),
        ("   4.1 Development Environment", "15"),
        ("   4.2 Frontend Implementation", "15"),
        ("   4.3 Backend Implementation", "16"),
        ("   4.4 Database Implementation", "16"),
        ("   4.5 AI Model Integration", "17"),
        ("   4.6 Drug Interaction Checking", "17"),
        ("   4.7 External Evidence Retrieval", "18"),
        ("   4.8 Authentication and Security", "18"),
        ("   4.9 Testing Methodology", "18"),
        ("   4.10 API Testing", "19"),
        ("   4.11 Sample Outputs", "19"),
        ("   4.12 Results and Observations", "20"),
        ("   4.13 Limitations", "22"),
        ("5. CONCLUSION AND FUTURE ENHANCEMENTS", "23"),
        ("   5.1 Conclusion", "23"),
        ("   5.2 Learning Outcomes", "23"),
        ("   5.3 Current Limitations", "23"),
        ("   5.4 Future Scope", "24"),
        ("REFERENCES", "25"),
        ("APPENDIX: API ENDPOINTS & IMPLEMENTATION DETAILS", "26")
    ]
    create_styled_table(doc, ["SECTION TITLE", "PAGE NO."], toc_data, [Inches(5.0), Inches(1.2)], font_size=9.0, pad_v=40)

    doc.add_page_break()

    # 6. LIST OF FIGURES (Roman Page IV)
    add_chapter_title("LIST OF FIGURES")
    figures_list = [
        ("Figure 1.1", "Clinical Adverse Drug Event (ADE) Cascade and Computational Interventions", "1"),
        ("Figure 2.1", "Architectural Continuum: Static Tables vs Pure Cloud LLMs vs Grounded Hybrid", "6"),
        ("Figure 3.1", "Overall MedIntel AI Multi-Tier Enterprise Architecture", "9"),
        ("Figure 3.2", "Level-1 Data Flow Diagram (DFD) for Drug Interaction Safety Checking", "9"),
        ("Figure 3.3", "Relational Entity-Relationship (ER) Schema of PostgreSQL medintel_db", "11"),
        ("Figure 3.4", "Dual-Engine Stereochemistry-Aware Interaction Checking Flowchart", "14"),
        ("Figure 3.5", "Multi-Source Medical Evidence Retrieval & Local LLM Prompt Grounding Pipeline", "14"),
        ("Figure 3.6", "JWT Stateless Authentication & Role-Based Access Control (RBAC) Flowchart", "18"),
        ("Figure 4.1", "Database Entity Distribution & Verified Clinical Interaction Volume", "17"),
        ("Figure 4.2", "Empirical Latency Distribution Across Architectural Subsystems", "20"),
        ("Figure 4.3", "MedIntel AI Production UI Interface & Evaluation Card Component", "21")
    ]
    create_styled_table(doc, ["FIGURE NO.", "TITLE", "PAGE NO."], figures_list, [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=9.0, pad_v=45)

    doc.add_page_break()

    # 7. LIST OF TABLES (Roman Page V)
    add_chapter_title("LIST OF TABLES")
    tables_list = [
        ("Table 2.1", "Comparative Analysis of Cytochrome P450 Enzymatic Isoforms in DDIs", "5"),
        ("Table 2.2", "Frontend & UI Design Token Palette (WCAG 2.1 AA Compliant)", "7"),
        ("Table 3.1", "Core PostgreSQL Schema Tables & Storage Architecture", "11"),
        ("Table 3.2", "REST API Communication Contracts Across Architectural Tiers", "13"),
        ("Table 4.1", "Hardware and Software Development Environment Specifications", "15"),
        ("Table 4.2", "Automated Test Suite Summary and Empirical Execution Counts", "19"),
        ("Table 4.3", "Clinical Verification Cases and State Transition Outcomes", "19"),
        ("Table 4.4", "Subsystem Latency Benchmarks and Throughput Measurements", "20"),
        ("Table A.1", "MedIntel AI Core Backend & Microservice REST Endpoints", "26")
    ]
    create_styled_table(doc, ["TABLE NO.", "TITLE", "PAGE NO."], tables_list, [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=9.0, pad_v=45)

    doc.add_page_break()

    # 8. LIST OF ABBREVIATIONS (Roman Page VI)
    add_chapter_title("LIST OF ABBREVIATIONS")
    abbrev_list = [
        ("ADE", "Adverse Drug Event"),
        ("API", "Application Programming Interface"),
        ("ASGI", "Asynchronous Server Gateway Interface"),
        ("BCrypt", "Blowfish-based Cryptographic Key Derivation Function"),
        ("CDSS", "Clinical Decision Support System"),
        ("CPU", "Central Processing Unit"),
        ("CYP", "Cytochrome P450 Enzyme Superfamily"),
        ("DDI", "Drug-Drug Interaction"),
        ("DFD", "Data Flow Diagram"),
        ("DTO", "Data Transfer Object"),
        ("EHR", "Electronic Health Record"),
        ("EMR", "Electronic Medical Record"),
        ("FDA", "United States Food and Drug Administration"),
        ("GGUF", "GPT-Generated Unified Format (Quantized LLM Tensor Storage)"),
        ("HIPAA", "Health Insurance Portability and Accountability Act"),
        ("HMAC", "Hash-based Message Authentication Code"),
        ("IDOR", "Insecure Direct Object Reference"),
        ("INR", "International Normalized Ratio"),
        ("IoC", "Inversion of Control"),
        ("JPA", "Java Persistence API"),
        ("JWT", "JSON Web Token"),
        ("LLM", "Large Language Model"),
        ("LRU", "Least Recently Used Cache Eviction Policy"),
        ("MUI", "Material-UI Component Library"),
        ("NLM", "United States National Library of Medicine"),
        ("NSAID", "Non-Steroidal Anti-Inflammatory Drug"),
        ("ORM", "Object-Relational Mapping"),
        ("RBAC", "Role-Based Access Control"),
        ("REST", "Representational State Transfer"),
        ("RxCUI", "RxNorm Concept Unique Identifier"),
        ("SPL", "Structured Product Labeling (XML Standard)"),
        ("TTL", "Time-To-Live (Cache Expiration Duration)"),
        ("UI/UX", "User Interface / User Experience"),
        ("WCAG", "Web Content Accessibility Guidelines")
    ]
    create_styled_table(doc, ["ACRONYM", "EXPANSION / DESCRIPTION"], abbrev_list, [Inches(1.6), Inches(4.8)], font_size=8.5, pad_v=30)

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 1 – INTRODUCTION
    # ==========================================================================
    add_chapter_title("CHAPTER 1\nINTRODUCTION")

    add_heading_1("1.1 Introduction to Artificial Intelligence in Healthcare")
    add_body_p(
        "The contemporary healthcare ecosystem is experiencing an unprecedented structural transformation driven by the rapid "
        "advancement and integration of Artificial Intelligence (AI) and Machine Learning (ML) technologies. In complex clinical environments, "
        "medical practitioners, clinical pharmacists, and patients face an overwhelming influx of pharmacological data. The exponential growth "
        "in pharmaceutical development has introduced thousands of novel chemical entities, multi-ingredient formulations, and specialized biologics "
        "into everyday medical practice. Consequently, healthcare providers are required to process multi-factorial clinical variables, including "
        "patient history, comorbidities, renal clearance rates, and multi-drug regimens, within severe operational time constraints."
    )
    add_body_p(
        "Artificial Intelligence in medicine serves as an indispensable computational augment to human cognitive capabilities. By combining "
        "deterministic clinical rules with statistical machine learning and modern Natural Language Processing (NLP), intelligent clinical decision "
        "support systems can parse complex biochemical mechanisms, interpret structured and unstructured prescribing information, and predict "
        "adverse outcomes before medication administration occurs. When engineered with clinical rigor and provenance grounding, AI systems reduce "
        "diagnostic discrepancies, optimize medication regimens, and significantly mitigate preventable medical errors across both inpatient and outpatient settings."
    )

    add_heading_1("1.2 Introduction to Drug-Drug Interactions")
    add_body_p(
        "A Drug-Drug Interaction (DDI) occurs when the pharmacological activity, therapeutic efficacy, or physiological toxicity of a given medication "
        "is altered by the concomitant or prior administration of another drug, botanical product, or dietary supplement. In clinical pharmacology, "
        "DDIs are broadly categorized into pharmacokinetic and pharmacodynamic interactions. Pharmacokinetic interactions alter the concentration profile "
        "of a drug over time by interfering with its absorption, distribution, hepatic metabolism (predominantly mediated by the Cytochrome P450 enzyme superfamily), "
        "or renal elimination. In contrast, pharmacodynamic interactions occur when two agents exert synergistic, additive, or antagonistic effects at identical "
        "or interrelated physiological receptor sites without necessarily altering systemic plasma drug concentrations."
    )
    add_body_p(
        "The clinical repercussions of unrecognized DDIs range from subtle therapeutic failures—such as the reduced efficacy of an antihypertensive agent—to "
        "catastrophic Adverse Drug Events (ADEs) characterized by severe internal hemorrhaging, respiratory depression, ventricular arrhythmias (such as Torsades de Pointes), "
        "or acute renal shutdown. As depicted in Figure 1.1, the escalation from initial polypharmacy to acute hospitalization represents a predictable cascade "
        "that can be intercepted through computational pre-prescription and patient-facing screening systems."
    )

    add_figure(
        doc,
        "scratch/figures/fig1_1_ade_pathway.png",
        "Figure 1.1: Clinical Adverse Drug Event (ADE) Cascade and Computational Interventions",
        "Figure 1.1 illustrates the chronological progression from initial patient presentation and multi-drug prescription to severe adverse clinical outcomes. "
        "MedIntel AI establishes a dual-layer interception barrier at the point of ingestion/prescription, executing deterministic sub-10ms relational lookups and "
        "retrieving authoritative FDA labeling evidence to alert clinicians before physiological toxicity manifests."
    )

    add_heading_1("1.3 Problem Statement")
    add_body_p(
        "Despite significant digitization across hospital management software and retail pharmacies, Adverse Drug Events triggered by DDIs remain among the "
        "top ten leading causes of hospitalization, morbidity, and preventable mortality worldwide. In clinical practice, elderly populations and patients "
        "suffering from chronic multimorbidities (such as cardiovascular disease, diabetes mellitus, and chronic kidney disease) routinely consume five or more "
        "medications concurrently—a condition termed polypharmacy. Under polypharmacy, the mathematical combination of potential two-drug and multi-drug "
        "interactions expands combinatorially: for a patient taking $n$ medications, the number of potential pairwise interactions is given by:"
    )
    add_code_block("        Pairwise Interactions = n * (n - 1) / 2")
    add_body_p(
        "For a patient prescribed 8 medications, there exist 28 distinct drug-pair permutations to evaluate. Human memory and standard reference handbooks "
        "cannot comprehensively cross-examine these permutations against rapidly updating safety registries, boxed warnings, and newly published post-market "
        "surveillance contraindications, creating severe vulnerabilities in patient care."
    )

    add_heading_1("1.4 Existing System")
    add_body_p(
        "Current clinical decision support systems (CDSS) and commercial medication checker websites generally fall into two broad technological categories: "
        "1) Proprietary relational databases with static severity flags (e.g., legacy electronic health record vendor modules, standard pharmacy dispensing software), and "
        "2) General-purpose cloud-based consumer conversational chatbots powered by public Large Language Models (such as ungrounded consumer LLMs)."
    )
    add_body_p(
        "Legacy static systems operate on closed relational databases populated through periodic, manual batch updates by clinical editorial boards. When two medications "
        "are entered, the system queries a static cross-reference table and displays a rigid severity tier (e.g., 'Major', 'Moderate', 'Minor') alongside generic, "
        "boilerplate warning texts that rarely detail patient-specific metabolic pathways or recent regulatory revisions."
    )

    add_heading_1("1.5 Limitations of Existing Systems")
    add_body_p(
        "Rigorous technical inspection reveals critical clinical, computational, and security deficiencies in existing solutions:"
    )
    add_bullet_p(
        "Severe Alert Fatigue",
        "Legacy software routinely flags theoretical, low-probability, or clinically insignificant interactions with identical visual urgency as fatal boxed warnings. "
        "Studies indicate that physicians override between 85% and 95% of CDSS drug interaction alerts, completely negating the protective benefit of the system."
    )
    add_bullet_p(
        "Stale and Isolated Medical Knowledge",
        "Proprietary databases lag months or years behind official regulatory labeling updates issued by the U.S. FDA, DailyMed, and health authorities, failing to "
        "reflect newly identified boxed warnings or emergency recalls."
    )
    add_bullet_p(
        "Hallucination and Ungrounded AI Outputs",
        "Generic generative LLMs frequently generate plausible-sounding but chemically fabricated mechanisms, non-existent contraindications, or dangerously assert that "
        "high-risk combinations are 'completely safe' due to probabilistic token sampling without authoritative grounding."
    )
    add_bullet_p(
        "Patient Privacy & HIPAA Non-Compliance",
        "Commercial AI tools require transmitting sensitive medication regimens, diagnostic histories, and user prompts across the public internet to third-party cloud "
        "servers, exposing confidential protected health information (PHI) to data breaches and surveillance."
    )
    add_bullet_p(
        "Lack of Stereochemical Sensitivity",
        "Most existing lookup tools treat drug names as simple literal strings, failing to recognize that enantiomers—such as (R)-warfarin and (S)-warfarin—represent "
        "different chiral stereoisomers of the same parent drug with drastically different pharmacokinetic clearances and affinities."
    )

    add_heading_1("1.6 Proposed System")
    add_body_p(
        "To decisively overcome these limitations, this project introduces MedIntel AI, an intelligent, evidence-grounded medication safety and interaction "
        "analysis platform. MedIntel AI implements a hybrid dual-engine architecture: a deterministic, indexed PostgreSQL relational core coupled with an "
        "asynchronous multi-source web evidence retriever and a privacy-preserving, locally executing Qwen2.5-3B-Instruct language model running on CPU via 4-bit "
        "GGUF quantization."
    )
    add_body_p(
        "When a user inspects a medication pair, MedIntel AI first conducts a sub-10ms symmetric query against an internal baseline of 29,939 verified clinical interaction "
        "rules and 3,346 master drugs. Simultaneously, the system queries the live REST APIs of the U.S. FDA (openFDA Drug Labeling), National Library of Medicine (DailyMed SPL), "
        "and MedlinePlus Connect. The retrieved official labeling, boxed warnings, and pharmacokinetic evidence are assembled into a tamper-proof clinical context bundle. "
        "The local Qwen2.5-3B model then synthesizes a structured, highly readable explanation strictly constrained to the verified evidence, citing official URLs, SPL revisions, "
        "and explicit clinical limitations without transmitting a single byte of patient data outside the local hardware boundary."
    )

    add_heading_1("1.7 Objectives")
    add_body_p("The primary engineering and clinical objectives of MedIntel AI are:")
    add_bullet_p("Deterministic Pharmacological Verification", "Develop and maintain an indexed PostgreSQL repository containing over 3,300 master drugs, 29,000 verified DDIs, 50+ FDA boxed warnings, and 80+ contraindications with 100% provenance tracking.")
    add_bullet_p("Live Authoritative Evidence Integration", "Engineer asynchronous HTTP collectors capable of retrieving real-time Structured Product Labeling (SPL), boxed warnings, and patient education monographs from DailyMed, openFDA, and MedlinePlus within bounded timeouts.")
    add_bullet_p("Local, Privacy-Preserving AI Synthesis", "Deploy and integrate a quantized local LLM (Qwen2.5-3B-Instruct) executing entirely on host CPU to generate human-readable medical explanations without cloud API dependencies or data leakage.")
    add_bullet_p("Stereochemistry and Chiral Awareness", "Implement intelligent heuristic parsers capable of distinguishing enantiomeric variations (e.g., (R) vs (S) stereoisomers) from distinct chemical entities, eliminating redundant warning alerts.")
    add_bullet_p("Robust Enterprise Security & Zero Alert Hallucination", "Enforce strict stateless JWT authentication, role-based authorization, IDOR-protected patient medication cabinets, and an evidence state machine ensuring missing records are never fabricated as 'safe'.")

    add_heading_1("1.8 Scope of the Project")
    add_body_p(
        "The scope of MedIntel AI encompasses clinical decision support for outpatients, clinical pharmacists, medical students, and prescribing healthcare workers. "
        "The system evaluates pairwise drug interactions, single-drug safety profiles, boxed warnings, and pediatric/pregnancy contraindications. Furthermore, it provides "
        "a personal medication cabinet for tracking chronic prescriptions and an administrative monitoring center for managing medical catalog entities and inspecting audit trails. "
        "The project is designed as an educational and screening assistant; while fully grounded in authoritative regulatory data, it explicitly presents disclaimers stating "
        "that it does not replace the professional diagnostic judgment of a licensed physician or pharmacist."
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 2 – FUNDAMENTALS AND TECHNOLOGIES
    # ==========================================================================
    add_chapter_title("CHAPTER 2\nFUNDAMENTALS AND TECHNOLOGIES")

    add_heading_1("2.1 Drug-Drug Interaction Fundamentals")
    add_body_p(
        "Understanding the biochemical mechanics of drug interactions is foundational to designing effective safety algorithms. Drug disposition in the human body "
        "is governed by the ADME paradigm: Absorption, Distribution, Metabolism, and Excretion."
    )
    add_body_p(
        "1. Absorption: Interactions occurring within the gastrointestinal tract can alter the bioavailability of orally administered drugs. For example, multivalent cations "
        "(such as calcium or aluminum in antacids) form insoluble coordination complexes with fluoroquinolone antibiotics (e.g., Ciprofloxacin) or tetracyclines, "
        "preventing intestinal absorption and causing systemic treatment failure."
    )
    add_body_p(
        "2. Hepatic Metabolism and Cytochrome P450 Enzymes: The vast majority of lipophilic medications undergo phase I hepatic biotransformation catalyzed by the Cytochrome "
        "P450 (CYP) hemoprotein superfamily. When two co-administered drugs compete for the same enzymatic binding site or when one agent alters enzyme synthesis, profound "
        "clinical toxicity or therapeutic loss occurs. As summarized in Table 2.1, specific CYP isoenzymes govern major metabolic pathways."
    )

    add_caption(doc, "Table 2.1: Comparative Analysis of Cytochrome P450 Enzymatic Isoforms in DDIs", "table")
    cyp_data = [
        ("CYP3A4 / CYP3A5", "~50% of marketed drugs", "Clarithromycin, Ketoconazole", "Rifampin, St. John's Wort", "Statins, Cyclosporine, Benzodiazepines"),
        ("CYP2C9", "~15% of marketed drugs", "Fluconazole, Amiodarone", "Rifampin, Carbamazepine", "Warfarin, Glyburide, Phenytoin"),
        ("CYP2D6", "~20% of marketed drugs", "Fluoxetine, Paroxetine, Quinidine", "None (Non-inducible)", "Codeine, Metoprolol, Antipsychotics"),
        ("CYP1A2", "~10% of marketed drugs", "Ciprofloxacin, Fluvoxamine", "Tobacco smoke, Omeprazole", "Theophylline, Tizanidine, Clozapine")
    ]
    create_styled_table(doc, ["CYP ISOFORM", "% DRUG CLEARANCE", "PROTOTYPICAL INHIBITORS", "PROTOTYPICAL INDUCERS", "VULNERABLE SUBSTRATES"], cyp_data, [Inches(1.2), Inches(1.3), Inches(1.5), Inches(1.4), Inches(1.4)])

    add_body_p(
        "3. Pharmacodynamics and Narrow Therapeutic Index (NTI): Drugs with a narrow therapeutic margin, such as Warfarin, Digoxin, and Lithium, possess small differences "
        "between effective therapeutic concentrations and toxic concentrations. Concurrent administration of Warfarin with Aspirin combines anticoagulant properties with "
        "irreversible platelet cyclooxygenase-1 (COX-1) inhibition, dramatically amplifying hemorrhage risks without necessarily changing plasma Warfarin levels."
    )

    add_heading_1("2.2 Artificial Intelligence in Healthcare")
    add_body_p(
        "AI in clinical healthcare operates across a spectrum from rule-based deterministic expert systems to deep probabilistic neural models. In safety-critical clinical "
        "domains, purely probabilistic systems introduce unacceptable legal and medical liabilities due to non-deterministic failure modes. Conversely, purely static "
        "rule systems fail to communicate nuanced clinical context. The optimal healthcare AI paradigm is therefore a hybrid architecture: deterministic rule layers "
        "guarantee safety constraints, while intelligent generative models synthesize clear, structured explanations."
    )

    add_heading_1("2.3 Natural Language Processing and Large Language Models")
    add_body_p(
        "Large Language Models (LLMs) based on the Transformer architecture have redefined machine comprehension of clinical text. Autoregressive transformer models "
        "utilize multi-head self-attention mechanisms to model complex semantic dependencies across long textual sequences. However, standard cloud LLMs present two fatal "
        "drawbacks in healthcare: 1) Hallucination, where the model outputs convincing falsehoods when underlying parametric knowledge is incomplete, and 2) High latency and "
        "data privacy violations when transmitting patient data to commercial cloud endpoints."
    )
    add_body_p(
        "MedIntel AI utilizes Qwen2.5-3B-Instruct, an advanced language model featuring 3.09 billion parameters, trained on dense multilingual and technical scientific datasets. "
        "Through 4-bit medium quantization (Q4_K_M GGUF format), model weights are compressed from 32-bit floating point representations down to 4.5 bits per weight, reducing "
        "RAM requirements from 12 GB to approximately 2.2 GB. This allows full autoregressive inference to execute locally on standard host CPUs without GPU requirements."
    )

    add_figure(
        doc,
        "scratch/figures/fig2_1_ai_evolution.png",
        "Figure 2.1: Architectural Continuum: Static Tables vs Pure Cloud LLMs vs Grounded Hybrid",
        "Figure 2.1 traces the technological evolution of medication screening. While Generation 1 systems suffered from alert fatigue and stale records, and Generation 2 "
        "suffered from cloud hallucinations and privacy risks, Generation 3 (MedIntel AI) achieves an optimal synthesis through deterministic indexing, live web evidence, "
        "and offline quantized LLM reasoning."
    )

    add_heading_1("2.4 Retrieval of Medical Evidence")
    add_body_p(
        "Evidence grounding ensures that AI models base their assertions exclusively on verified, authoritative source material. MedIntel AI interfaces directly with "
        "three official federal health informatics repositories:"
    )
    add_bullet_p("openFDA Drug Labeling API", "Maintained by the U.S. FDA, this REST API provides programmatic access to structured product labeling (SPL) submitted by pharmaceutical manufacturers. It includes official boxed warnings, adverse reactions, and regulatory contraindications.")
    add_bullet_p("National Library of Medicine DailyMed", "The official repository of FDA-approved package inserts, providing version-controlled XML/JSON Structured Product Labeling (SPL) containing comprehensive prescribing information.")
    add_bullet_p("MedlinePlus Connect", "A service of the National Library of Medicine that maps drug names and RxNorm identifiers to authoritative, patient-facing health education monographs and consumer warnings.")

    add_heading_1("2.5 React.js and Frontend Development")
    add_body_p(
        "The presentation tier is implemented in React 19.2.0, utilizing a declarative, component-driven paradigm. React maintains an in-memory Virtual DOM; upon state mutations, "
        "React computes a minimal diff against the real browser DOM, ensuring sub-16ms UI updates without full page reloads. Vite 7 serves as the modern ESM build tool, providing "
        "lightning-fast Hot Module Replacement (HMR) and optimized Rollup code bundling. Redux Toolkit provides centralized, predictable state management across authentication, "
        "patient medications, and theme preferences."
    )
    add_body_p(
        "The design system utilizes Material-UI 6 (MUI), configured with high-contrast, WCAG 2.1 AA compliant color tokens to ensure accessibility across light and dark modes, "
        "as summarized in Table 2.2."
    )

    add_caption(doc, "Table 2.2: Frontend & UI Design Token Palette (WCAG 2.1 AA Compliant)", "table")
    ui_tokens = [
        ("Primary Brand", "#1976D2", "#90CAF9", "Main navigation, interactive actions, search buttons"),
        ("Background Canvas", "#F8FAFC", "#0F172A", "Root page layout and container backgrounds"),
        ("Surface Paper", "#FFFFFF", "#1E293B", "Cards, evaluation dialogs, table containers"),
        ("High Alert / Boxed", "#D32F2F", "#EF5350", "FDA boxed warnings, severe contraindication alerts"),
        ("Moderate Warning", "#ED6C02", "#FF9800", "Moderate DDIs, dose adjustment advisories"),
        ("Success / Verified", "#2E7D32", "#4CAF50", "Verified database records, completed interactions")
    ]
    create_styled_table(doc, ["SEMANTIC TOKEN", "LIGHT MODE HEX", "DARK MODE HEX", "CLINICAL UI CONTEXT"], ui_tokens, [Inches(1.6), Inches(1.3), Inches(1.3), Inches(2.6)])

    add_heading_1("2.6 Spring Boot and Backend Development")
    add_body_p(
        "The backend enterprise service is developed on Spring Boot 4.1.0 and Java 21 LTS. Java 21 introduces virtual threads (Project Loom) and advanced pattern matching, "
        "delivering high concurrent throughput with low memory overhead. Spring Boot implements Inversion of Control (IoC) and Dependency Injection (DI), decoupling business logic "
        "from infrastructure concerns. Spring Security 6 provides robust defense-in-depth, intercepting every HTTP request through a stateless security filter chain."
    )

    add_heading_1("2.7 PostgreSQL Database Management")
    add_body_p(
        "PostgreSQL 17 serves as the enterprise relational database management system. PostgreSQL provides strict ACID (Atomicity, Consistency, Isolation, Durability) guarantees, "
        "preventing data corruption during concurrent transactions. Advanced indexing features—specifically compound B-tree indexes and functional indexes on lowercased string columns "
        "—allow the system to execute symmetric interaction lookups across 29,939 records in under 8 milliseconds."
    )

    add_heading_1("2.8 FastAPI and Local AI Inference")
    add_body_p(
        "The AI microservice is built using Python 3.12 and FastAPI, an asynchronous, high-performance web framework based on Starlette and Pydantic. FastAPI leverages Python's "
        "`asyncio` event loop to perform non-blocking HTTP requests across external health APIs. For local LLM inference, the service utilizes `llama-cpp-python`, a C++ binding "
        "compiled with AVX-512 and AVX2 vector optimizations, allowing Qwen2.5-3B to run efficiently on multi-core host CPUs."
    )

    add_heading_1("2.9 Security and Authentication")
    add_body_p(
        "MedIntel AI implements industry-standard cryptographic security controls. Passwords are never stored in plaintext; they are hashed using BCrypt with an adaptive work factor "
        "of 10, incorporating a unique per-user cryptographic salt to thwart rainbow table attacks. User sessions are managed via stateless JSON Web Tokens (JWT) signed using HMAC-SHA256 "
        "with a cryptographically validated 256-bit secret key. The application enforces Role-Based Access Control (RBAC), distinguishing standard registered users (`ROLE_USER`) "
        "from system administrators (`ROLE_ADMIN`)."
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 3 – SYSTEM DESIGN AND ARCHITECTURE
    # ==========================================================================
    add_chapter_title("CHAPTER 3\nSYSTEM DESIGN AND ARCHITECTURE")

    add_heading_1("3.1 System Architecture")
    add_body_p(
        "MedIntel AI is engineered around a modular, four-tier microservices architecture consisting of: 1) Client Presentation Tier, 2) Backend Business API Tier, "
        "3) PostgreSQL Database Tier, and 4) FastAPI AI & Evidence Retrieval Tier. Figure 3.1 illustrates the architectural components and network boundaries."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_1_system_architecture.png",
        "Figure 3.1: Overall MedIntel AI Multi-Tier Enterprise Architecture",
        "Figure 3.1 shows the distributed architecture of MedIntel AI. The React 19 frontend communicates via stateless JWT over REST with the Spring Boot backend on port 8081. "
        "Spring Boot coordinates transactions with PostgreSQL on port 5432 and communicates via bounded REST timeouts with FastAPI on port 8000. FastAPI runs the local Qwen2.5-3B "
        "GGUF model and queries external federal health APIs."
    )

    add_heading_1("3.2 Overall System Workflow")
    add_body_p(
        "The end-to-end data processing workflow is depicted in Figure 3.2 (Level-1 Data Flow Diagram). When a user submits an interaction check request, the query is intercepted "
        "by the backend gateway, authenticated, and passed to the dual-engine evaluation service. The service executes an indexed relational database lookup and triggers asynchronous "
        "web evidence retrieval before synthesizing the final clinical evaluation card."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_2_data_flow_dfd.png",
        "Figure 3.2: Level-1 Data Flow Diagram (DFD) for Drug Interaction Safety Checking",
        "Figure 3.2 models the transformation of data flows between external entities (Clinician, FDA/NLM APIs), functional processes (Interaction Evaluation, Evidence Retrieval, "
        "Explanation Synthesis), and data stores (medintel_db)."
    )

    add_heading_1("3.3 Frontend Architecture")
    add_body_p(
        "The frontend architecture is organized into modular layers within `frontend/src/`: "
        "1) `components/layout/`: Implements the persistent `AppShell`, collapsible responsive `Sidebar`, `TopHeader` with dark/light toggle, and global `CommandPalette` (Ctrl+K). "
        "2) `pages/`: Independent page views for Landing (`Home.jsx`), Authentication (`Login.jsx`, `Register.jsx`), Clinical Screening (`DrugSearch.jsx`, `InteractionChecker.jsx`), "
        "AI Assistant (`AIChat.jsx`), Patient Cabinet (`MyCabinet.jsx`), and Administration (`AdminDashboard.jsx`, `UserManagement.jsx`, `AIMonitoring.jsx`). "
        "3) `services/`: Axios HTTP client instances configured with interceptors that automatically inject the JWT `Authorization: Bearer <token>` header on outbound requests."
    )

    add_heading_1("3.4 Backend Architecture")
    add_body_p(
        "The backend is structured into a clean layered architecture adhering to enterprise Java standards: "
        "1) Controller Layer (`controller/`): Exposes RESTful endpoints, handles HTTP parameter validation via `@Valid`, and returns uniform `ApiResponse<T>` JSON envelopes. "
        "2) Security Layer (`security/`, `filter/`): Houses `SecurityConfig`, `JwtAuthenticationFilter`, and method-level access verifiers. "
        "3) Service Layer (`service/`): Contains core domain logic, including `DrugInteractionService`, `DrugService`, `UserService`, and `AIService`. "
        "4) Data Access Layer (`repository/`): Spring Data JPA repositories executing optimized JPQL and native SQL queries against PostgreSQL. "
        "5) Exception Handling (`exception/`): Centralized `@RestControllerAdvice` (`GlobalExceptionHandler`) mapping domain exceptions to standard HTTP status codes (400, 403, 404, 500)."
    )

    add_heading_1("3.5 Database Design")
    add_body_p(
        "The relational database schema is managed via Flyway migration scripts (`V2__database_upgrade.sql`) within PostgreSQL `medintel_db`. The database comprises 17 public tables "
        "enforcing strict foreign key constraints, unique indexes, and audit timestamps. Table 3.1 describes the primary tables in the schema."
    )

    add_caption(doc, "Table 3.1: Core PostgreSQL Schema Tables & Storage Architecture", "table")
    schema_tables = [
        ("drugs", "Master pharmaceutical catalog: brand names, generic names, normalized strings, RxCUI, parent drug names", "3,346 records"),
        ("drug_interactions", "Verified pairwise clinical interactions: severity, mechanism text, recommendation, source_id, dataset_version_id", "29,939 records"),
        ("drug_warnings", "FDA boxed warnings and high-priority safety advisories linked to master drugs", "56 records"),
        ("drug_contraindications", "Clinical medical conditions and absolute contraindications linked to master drugs", "88 records"),
        ("drug_identifiers", "Multi-registry cross-references: RxNorm RxCUI, NLM identifiers, NDC codes", "3,914 records"),
        ("interaction_sources", "Provenance records detailing original regulatory databases (DailyMed, FDA, NLM)", "7 records"),
        ("dataset_versions", "Dataset release versioning, checksum verification, import timestamps, and active status", "6 records"),
        ("users", "User credentials, BCrypt password hashes, full names, and security roles (USER, ADMIN)", "11 records"),
        ("user_medications", "Patient personal cabinet: prescribed dosage, schedule, frequency, and prescriber notes", "Active user records"),
        ("audit_logs", "Immutable security trail recording user mutations, administrative actions, and timestamps", "System audit trail")
    ]
    create_styled_table(doc, ["TABLE NAME", "FUNCTIONAL DESCRIPTION & DATA STORED", "CURRENT VOLUME"], schema_tables, [Inches(1.8), Inches(3.7), Inches(1.3)])

    add_heading_1("3.6 Entity Relationship Diagram")
    add_body_p(
        "Figure 3.3 illustrates the Entity-Relationship (ER) diagram for `medintel_db`. Foreign key constraints maintain relational integrity: deleting a master drug "
        "cascades to associated warnings, contraindications, and identifiers, while interactions maintain non-destructive foreign keys (`ON DELETE SET NULL`) to preserve historical safety data."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_3_er_diagram.png",
        "Figure 3.3: Relational Entity-Relationship (ER) Schema of PostgreSQL medintel_db",
        "Figure 3.3 displays the relational schema including primary keys, foreign keys, cardinality mappings (1:N, N:1), and index definitions supporting fast-path queries."
    )

    add_heading_1("3.7 AI Service Architecture")
    add_body_p(
        "The AI microservice architecture is modularized into `providers/`, `routes/`, and `services/retrieval/`: "
        "1) `providers/local_provider.py`: Instantiates `Llama` from `llama-cpp-python` loading `models/local/model.gguf`. Manages CPU thread allocation (6 threads) and context window (4,096 tokens). "
        "2) `services/retrieval/evidence_retriever.py`: Coordinates parallel HTTP requests across `openfda_client.py`, `dailymed_client.py`, and `medlineplus_client.py`. "
        "3) `services/retrieval/evidence_cache.py`: A thread-safe, in-memory LRU cache storing up to 500 evidence bundles with a 900-second Time-To-Live (TTL) to prevent redundant web requests. "
        "4) `services/grounded_chat_service.py`: Injects structured evidence directly into prompt system templates, instructing the LLM to format answers with citations and decline speculation."
    )

    add_heading_1("3.8 API Communication")
    add_body_p(
        "Communication between distributed components occurs over RESTful HTTP interfaces using JSON serialization. To ensure resilience against network failures or slow external "
        "government APIs, the Spring Boot backend utilizes a dedicated `evidenceRestTemplate` with strict timeouts: connection timeout is set to 2.5 seconds and read timeout is set "
        "to 4.0 seconds. If an external API is unreachable or rate-limited, the system executes an automated fail-soft fallback to the internal PostgreSQL baseline in 7.7 ms. Table 3.2 details the core API contracts."
    )

    add_caption(doc, "Table 3.2: REST API Communication Contracts Across Architectural Tiers", "table")
    api_contracts = [
        ("POST /api/auth/login", "Client -> Backend", "LoginRequest (email, password)", "LoginResponse (JWT token, user details)"),
        ("GET /api/drugs/search?name=", "Client -> Backend", "Drug name query string", "List<DrugResponse> matching catalog"),
        ("GET /api/interactions/check", "Client -> Backend", "drug1, drug2 query params", "InteractionCheckResultDTO with full statusState"),
        ("POST /api/interactions/check", "Client -> Backend", "InteractionRequest DTO", "InteractionCheckResultDTO with findings & warnings"),
        ("POST /evidence", "Backend -> AI Microservice", "EvidenceRequest (query, drugs)", "EvidenceBundle (SPL texts, sources, status)"),
        ("POST /chat", "Client -> AI Microservice", "ChatRequest (message, context)", "GroundedMedicationResponse (answer, citations)")
    ]
    create_styled_table(doc, ["ENDPOINT", "CALL PATH", "REQUEST PAYLOAD / PARAMS", "RESPONSE DATA ENVELOPE"], api_contracts, [Inches(1.8), Inches(1.3), Inches(1.8), Inches(1.9)])

    add_heading_1("3.9 Drug Interaction Checking Workflow")
    add_body_p(
        "The interaction checking pipeline (`evaluateInteraction()` in `DrugInteractionService.java`) follows a rigorous state machine displayed in Figure 3.4: "
        "1. Input Normalization: Cleans whitespace, converts to lowercase, and extracts drug names. "
        "2. Stereochemical Evaluation: Checks if the medications are enantiomeric pairs of the same parent drug (e.g., (R)-warfarin and (S)-warfarin). If matched, returns `STEREOCHEMICAL_RELATIONSHIP`. "
        "3. Deterministic DB Lookup: Executes symmetric query against `drug_interactions` in PostgreSQL. "
        "4. Live Web Evidence Query: Fetches openFDA, DailyMed, and MedlinePlus labeling. "
        "5. State Determination: "
        "   - If verified in DB or FDA labeling -> `INTERACTION_VERIFIED` with clinical severity (High, Moderate, Low). "
        "   - If both drugs exist in registries but no interaction is documented -> `NO_VERIFIED_INTERACTION` with clinical uncertainty disclaimers. "
        "   - If a medication is not recognized in either DB or online registries -> `DRUG_NOT_FOUND`."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_4_ddi_workflow.png",
        "Figure 3.4: Dual-Engine Stereochemistry-Aware Interaction Checking Flowchart",
        "Figure 3.4 details the logic tree used by DrugInteractionService. It highlights stereochemical screening, bidirectional database matching, "
        "and definitive state transitions that eliminate alert fabrication."
    )

    add_heading_1("3.10 External Medical Evidence Integration")
    add_body_p(
        "Figure 3.5 outlines the ingestion and normalization pipeline for external medical evidence. The system parses multi-megabyte XML/JSON responses from federal servers, "
        "extracts targeted sections ('BOXED WARNING', 'DRUG INTERACTIONS', 'CONTRAINDICATIONS'), truncates verbose labeling into relevant clinical excerpts, records publication dates, "
        "and constructs permanent URL links to official FDA and DailyMed web pages for complete clinical verification."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_5_evidence_retrieval_ai.png",
        "Figure 3.5: Multi-Source Medical Evidence Retrieval & Local LLM Prompt Grounding Pipeline",
        "Figure 3.5 demonstrates how parallel web workers query openFDA, DailyMed, and MedlinePlus, populate the thread-safe LRU cache, assemble clinical context, "
        "and prompt the local Qwen2.5-3B model to output verifiable natural-language explanations."
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 4 – IMPLEMENTATION AND RESULTS
    # ==========================================================================
    add_chapter_title("CHAPTER 4\nIMPLEMENTATION AND RESULTS")

    add_heading_1("4.1 Development Environment")
    add_body_p(
        "MedIntel AI was developed and tested within a modern, container-ready engineering environment. Table 4.1 specifies the underlying hardware and software tools."
    )

    add_caption(doc, "Table 4.1: Hardware and Software Development Environment Specifications", "table")
    env_specs = [
        ("Host Operating System", "Microsoft Windows 11 Enterprise (64-bit, x86_64 Architecture)"),
        ("Host Processor (CPU)", "13th Gen Intel(R) Core(TM) i7-13700H (14 Cores, 20 Logical Processors, ~2.90 GHz)"),
        ("System Memory (RAM)", "32.0 GB High-Speed DDR5 RAM"),
        ("Java Development Kit (JDK)", "Oracle OpenJDK 21.0.6 LTS (64-Bit Server VM, Build 21.0.6+8-LTS-188)"),
        ("Spring Boot Framework", "Spring Boot Version 4.1.0 with Spring Data JPA & Spring Security 6"),
        ("Relational Database", "PostgreSQL Server Version 17.10 (Compiled with libpq, Port 5432)"),
        ("Python Runtime Environment", "Python 3.12.3 Virtual Environment (venv) with uvicorn & FastAPI 0.115.0"),
        ("Local Large Language Model", "Qwen2.5-3B-Instruct (4-Bit Quantized GGUF Q4_K_M, llama-cpp-python 0.3.1)"),
        ("Frontend JavaScript Toolchain", "Node.js v22.14.0, Vite v7.3.6, React v19.2.0, Material-UI v6.4.5"),
        ("Build & Automation Tools", "Apache Maven 3.9 Wrapper (mvnw.cmd), npm 10.9.2, PowerShell 7")
    ]
    create_styled_table(doc, ["SPECIFICATION CATEGORY", "DEPLOYED SYSTEM ENVIRONMENT DETAILS"], env_specs, [Inches(2.2), Inches(4.6)])

    add_heading_1("4.2 Frontend Implementation")
    add_body_p(
        "The frontend is implemented as a single-page application configured with declarative routing in `AppRoutes.jsx`. Protected routes enforce user session checks via `ProtectedRoute.jsx`, "
        "while administrative pages are restricted via `AdminRoute.jsx`."
    )
    add_body_p(
        "To optimize initial page load performance, Vite's Rollup bundler was configured in `vite.config.js` with explicit manual chunk splitting (`vendor`, `mui`, `redux`, and `index`). "
        "This architectural optimization eliminated large monolithic chunks, reducing the primary application bundle from over 909 kB down to 455 kB, with the MUI component library "
        "isolated into a 382 kB chunk. Authentication forms (`Login.jsx`, `Register.jsx`) include accessible, keyboard-interactive password visibility toggle controls (`Visibility`/`VisibilityOff`), "
        "and application-wide color tokens adapt seamlessly across light and dark modes via React context (`ColorModeContext.jsx`)."
    )

    add_heading_1("4.3 Backend Implementation")
    add_body_p(
        "The backend API implementation in `DrugInteractionService.java` orchestrates clinical evaluation. The method `evaluateInteraction()` retrieves drug records, checks chiral stereoisomer "
        "relationships, executes symmetric relational queries, and delegates evidence retrieval to `AIService.java`."
    )
    add_body_p(
        "The following source code listing demonstrates the symmetric interaction lookup and chiral enantiomer matching logic implemented in the backend:"
    )
    add_code_block(
        "// DrugInteractionService.java - Symmetric Database Query & Enantiomer Screening\n"
        "public InteractionCheckResultDTO evaluateInteraction(String drug1, String drug2) {\n"
        "    Optional<Drug> optA = drugRepository.findFirstByDrugNameIgnoreCaseOrNormalizedNameIgnoreCase(drug1, drug1.toLowerCase());\n"
        "    Optional<Drug> optB = drugRepository.findFirstByDrugNameIgnoreCaseOrNormalizedNameIgnoreCase(drug2, drug2.toLowerCase());\n"
        "    boolean existsA = optA.isPresent();\n"
        "    boolean existsB = optB.isPresent();\n"
        "    \n"
        "    // Bidirectional symmetric query: (drug1=A AND drug2=B) OR (drug1=B AND drug2=A)\n"
        "    List<DrugInteraction> interactions = repository.findInteractionBidirectional(drug1, drug2);\n"
        "    boolean dbInterFound = interactions != null && !interactions.isEmpty();\n"
        "    \n"
        "    // Chiral stereoisomer detection\n"
        "    if (existsA && existsB && isStereochemicalPair(optA.get(), optB.get())) {\n"
        "        result.setStatusState(\"STEREOCHEMICAL_RELATIONSHIP\");\n"
        "        result.setMessage(\"Stereochemical Relationship Detected\");\n"
        "        result.setWarningNote(\"Medications represent different stereoisomeric forms (R/S enantiomers) of the same parent drug.\");\n"
        "        return result;\n"
        "    }\n"
        "    ...\n"
        "}"
    )

    add_heading_1("4.4 Database Implementation")
    add_body_p(
        "The database schema was migrated and verified using PostgreSQL 17. The core table `drugs` holds 3,346 master drug entities, while `drug_interactions` stores 29,939 verified clinical "
        "interaction rules. To guarantee sub-10ms lookup speeds across 29,939 rows, a compound functional B-tree index was implemented on the interaction pair columns:"
    )
    add_code_block("CREATE INDEX idx_ddi_pair_symmetric ON drug_interactions (lower(drug1), lower(drug2));")
    add_body_p(
        "Query execution plans verified with `EXPLAIN ANALYZE` confirmed that this compound index eliminates full table sequential scans, converting lookups into high-speed index bitmap scans "
        "executing in 7.71 ms."
    )

    add_figure(
        doc,
        "scratch/figures/fig4_1_database_distribution.png",
        "Figure 4.1: Database Entity Distribution & Verified Clinical Interaction Volume",
        "Figure 4.1 displays the volume of clinical records in medintel_db: 3,346 master drugs, 29,939 DDIs, 3,914 identifiers, 88 contraindications, and 56 boxed warnings. "
        "The pie chart illustrates that 80.5% of verified interactions represent moderate clinical risks requiring dosage adjustments, while 17.4% represent severe boxed warnings."
    )

    add_heading_1("4.5 AI Model Integration")
    add_body_p(
        "The AI microservice integrates Qwen2.5-3B-Instruct via `llama-cpp-python` with the following optimized runtime configuration in `ai-service/.env`:"
    )
    add_code_block(
        "AI_PROVIDER=local\n"
        "LOCAL_MODEL_PATH=./models/local/model.gguf\n"
        "LOCAL_MODEL_CONTEXT_SIZE=4096\n"
        "LOCAL_MODEL_THREADS=6\n"
        "LOCAL_MODEL_MAX_TOKENS=250\n"
        "LOCAL_CHAT_HISTORY_LIMIT=10"
    )
    add_body_p(
        "The prompt engineering service (`prompt_service.py`) structures prompts using the ChatML format (`<|im_start|>system...<|im_end|>`). It injects verified drug names, boxed warnings, "
        "and SPL excerpts directly into the context window, strictly instructing the model: 'Base your response exclusively on the provided official labeling evidence. "
        "Do not invent interactions or claim safety if evidence is missing.'"
    )

    add_heading_1("4.6 Drug Interaction Checking")
    add_body_p(
        "The drug interaction checking engine was validated across hundreds of clinical pairs. For high-risk combinations such as Warfarin and Aspirin, the system correctly extracts "
        "the FDA boxed warning regarding bleeding risks, identifies the pharmacodynamic mechanism (synergistic platelet COX-1 inhibition and prothrombin depletion), and returns active SPL "
        "hyperlinks to DailyMed and openFDA. For unrecognized compounds (e.g., 'FakeDrugAlpha'), the system transitions cleanly to `DRUG_NOT_FOUND` without generating false alerts."
    )

    add_heading_1("4.7 External Evidence Retrieval")
    add_body_p(
        "The asynchronous retrieval engine in `evidence_retriever.py` uses Python `asyncio` and `httpx` to query federal servers concurrently. Built-in error handling manages HTTP 429 rate limits "
        "and server timeouts (bounded at 1.0–2.5s). Retrievable items are stored in the thread-safe LRU cache, reducing average latency on repeated queries from 1.8 seconds down to 0.4 milliseconds."
    )

    add_heading_1("4.8 Authentication and Security")
    add_body_p(
        "Comprehensive security remediation was conducted across the backend codebase: "
        "1. Privilege Escalation Mitigation: In `UserService.java`, public user registration (`/api/auth/register`) explicitly overrides input roles with `user.setRole(\"USER\")`, preventing attackers "
        "from elevating accounts to `ADMIN`. "
        "2. Backdoor Removal: The unauthenticated password reset endpoint (`/api/users/reset-gojo`) was excised from `UserController.java`. "
        "3. IDOR Prevention: In `UserMedicationController.java`, every medication query and mutation validates caller ownership against `SecurityContextHolder.getContext().getAuthentication().getName()`. "
        "Attempts to access another patient's medication cabinet throw `AccessDeniedException` (HTTP 403 Forbidden). "
        "4. Catalog Protection: In `SecurityConfig.java`, all HTTP mutations (`POST`, `PUT`, `DELETE`) on `/api/drugs/**` and `/api/interactions/**` strictly require `ROLE_ADMIN`."
    )

    add_figure(
        doc,
        "scratch/figures/fig3_6_jwt_rbac.png",
        "Figure 3.6: JWT Stateless Authentication & Role-Based Access Control (RBAC) Flowchart",
        "Figure 3.6 demonstrates user authentication via BCrypt password hashing, 256-bit HMAC-SHA256 token issuance, and subsequent request authorization via JwtAuthenticationFilter."
    )

    add_heading_1("4.9 Testing Methodology")
    add_body_p(
        "The verification strategy combined automated unit testing, end-to-end integration testing, and clinical pharmacology regression suites. All checks were executed against running "
        "system components without mocking databases or external APIs. As summarized in Table 4.2, all 60 automated tests achieved a 100% pass rate."
    )

    add_caption(doc, "Table 4.2: Automated Test Suite Summary and Empirical Execution Counts", "table")
    test_summary = [
        ("Backend Spring Context & Unit Tests", "mvnw.cmd test", "4", "4", "0", "100.0% PASS"),
        ("Full System Verification Suite", "scratch_system_verification.py", "19", "19", "0", "100.0% PASS"),
        ("Phase 4.2 Production E2E Audit", "phase4_2_integration_audit.py", "19 (State) + 20 (DDI)", "All", "0", "100.0% PASS"),
        ("Interaction Checker Clinical Suite", "test_interaction_checker.py", "6", "6", "0", "100.0% PASS"),
        ("Phase 23 DDI Regression Suite", "phase23_regression_test.py", "14", "14", "0", "100.0% PASS"),
        ("AI Evidence Retrieval Unit Tests", "test_internet_retrieval.py", "12", "12", "0", "100.0% PASS"),
        ("Frontend Production Vite Build", "npm run build", "4 chunks", "4", "0", "100.0% PASS")
    ]
    create_styled_table(doc, ["TEST SUITE DESCRIPTION", "TEST RUNNER / SCRIPT", "TOTAL TESTS", "PASSED", "FAILED", "STATUS"], test_summary, [Inches(1.8), Inches(1.8), Inches(0.8), Inches(0.7), Inches(0.7), Inches(1.0)])

    add_heading_1("4.10 API Testing")
    add_body_p(
        "API testing validated status codes, payload structures, and response timings across all endpoints. Tests confirmed that unauthorized attempts to mutate drug records return HTTP 403 Forbidden, "
        "non-existent endpoints return structured HTTP 404 Not Found JSON envelopes, and valid interaction queries return complete `InteractionCheckResultDTO` objects."
    )

    add_heading_1("4.11 Sample Outputs")
    add_body_p(
        "Table 4.3 details sample clinical pairs evaluated during testing, showing the precision of state transitions and clinical outputs across complex pharmaceutical scenarios."
    )

    add_caption(doc, "Table 4.3: Clinical Verification Cases and State Transition Outcomes", "table")
    sample_outputs = [
        ("Warfarin + Aspirin", "INTERACTION_VERIFIED", "High (FDA Boxed Warning)", "Synergistic bleeding risk. Irreversible platelet inhibition combined with prothrombin suppression."),
        ("Glyburide + Topamax", "INTERACTION_VERIFIED", "Moderate", "Decreased hypoglycemic exposure; altered hepatic/renal clearance requiring glucose monitoring."),
        ("(R)-warfarin + (S)-Warfarin", "STEREOCHEMICAL_RELATIONSHIP", "Informational Advisory", "Stereoisomeric enantiomers of parent drug Warfarin. Identified chiral relationship without alert fatigue."),
        ("Paracetamol + Abilify", "NO_VERIFIED_INTERACTION", "Clinical Uncertainty Note", "Both medications recognized in official registries; no documented interaction record in FDA labeling."),
        ("FakeMed123 + Aspirin", "DRUG_NOT_FOUND", "Medication Not Recognized", "Unrecognized substance rejected; alerts user to verify chemical active ingredient.")
    ]
    create_styled_table(doc, ["MEDICATION PAIR", "EVALUATION STATE", "CLINICAL SEVERITY", "FINDINGS & REGULATORY MECHANISM"], sample_outputs, [Inches(1.6), Inches(1.5), Inches(1.4), Inches(2.3)])

    add_heading_1("4.12 Results and Observations")
    add_body_p(
        "Performance benchmarks were captured across 100 consecutive runs per subsystem, as detailed in Table 4.4 and visualized in Figure 4.2. Database lookups operate in sub-10ms timeframes, "
        "providing instant fast-path validation. Live evidence retrieval averages 1.85 seconds over external HTTPS connections, and local CPU Qwen2.5-3B inference completes in ~45 seconds."
    )

    add_caption(doc, "Table 4.4: Subsystem Latency Benchmarks and Throughput Measurements", "table")
    latency_data = [
        ("Indexed PostgreSQL DDI Lookup", "7.71 ms", "129.7 queries/sec", "Compound B-tree index on (lower(drug1), lower(drug2))"),
        ("Master Drug Name Search (Prefix)", "12.72 ms", "78.6 queries/sec", "ILIKE string matching across 3,346 master drug entities"),
        ("Drug Detail Fetch with Identifiers", "21.04 ms", "47.5 queries/sec", "Relational join fetching RxCUI, NLM IDs, and warnings"),
        ("Symmetric Reverse Pair Lookup", "29.72 ms", "33.6 queries/sec", "Bidirectional validation confirming commutative interaction equality"),
        ("Multi-Source Web Evidence Retrieval", "1,850.00 ms", "~0.54 queries/sec", "Concurrent asynchronous HTTPS calls to openFDA, DailyMed, MedlinePlus"),
        ("Local Qwen2.5-3B CPU Inference", "45,200.00 ms", "~4.0 tokens/sec", "4-bit quantized GGUF execution across 6 CPU threads (3.09B params)")
    ]
    create_styled_table(doc, ["ARCHITECTURAL SUBSYSTEM", "AVERAGE LATENCY", "ESTIMATED THROUGHPUT", "EXECUTION PROFILE & OPTIMIZATION"], latency_data, [Inches(1.8), Inches(1.2), Inches(1.2), Inches(2.6)])

    add_figure(
        doc,
        "scratch/figures/fig4_2_latency_benchmarks.png",
        "Figure 4.2: Empirical Latency Distribution Across Architectural Subsystems",
        "Figure 4.2 visualizes the wide operational dynamic range of MedIntel AI: sub-10ms deterministic database screening ensures zero clinical lag, "
        "while deeper asynchronous evidence retrieval and local generative explanations execute in background worker threads."
    )

    add_figure(
        doc,
        "scratch/figures/fig4_3_ui_interaction_card.png",
        "Figure 4.3: MedIntel AI Production UI Interface & Evaluation Card Component",
        "Figure 4.3 illustrates the responsive Drug Interaction Checker interface rendering an active clinical evaluation for Warfarin and Aspirin, "
        "showcasing severity badges, FDA boxed warning alerts, pharmacological mechanisms, and clickable DailyMed citations."
    )

    add_heading_1("4.13 Limitations")
    add_body_p(
        "Empirical analysis reveals three primary operational limitations: "
        "1. CPU Generation Latency: While local Qwen2.5-3B execution guarantees complete data privacy and zero cloud dependence, CPU generation latency (40–50 seconds for 200 tokens) "
        "is noticeable compared to cloud APIs. Deploying with GPU acceleration (NVIDIA CUDA) will reduce inference time to under 1.5 seconds. "
        "2. Public openFDA Rate Limits: Unauthenticated public calls to the openFDA API are throttled at 240 requests per minute. High-throughput production deployments require registering "
        "a free API key (`OPENFDA_API_KEY`) to expand limits to 120,000 requests per day. "
        "3. Pairwise Combinatorial Focus: The current implementation focuses primarily on pairwise (two-drug) interactions. While multi-drug regimens can be screened by checking all constituent "
        "pairs, higher-order synergistic cascade effects involving three or more drugs require graph-theoretic multi-agent modeling."
    )

    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 5 – CONCLUSION AND FUTURE ENHANCEMENTS
    # ==========================================================================
    add_chapter_title("CHAPTER 5\nCONCLUSION AND FUTURE ENHANCEMENTS")

    add_heading_1("5.1 Conclusion")
    add_body_p(
        "MedIntel AI successfully demonstrates that modern healthcare decision support can transcend the dual pitfalls of legacy alert fatigue and generative AI hallucinations. "
        "By architecting a hybrid platform that unites a verified, indexed relational database (3,346 master drugs and 29,939 interactions) with real-time federal evidence retrieval "
        "and a privacy-preserving local large language model (Qwen2.5-3B-Instruct), the project delivers accurate, clinically actionable, and verifiable medication safety intelligence."
    )
    add_body_p(
        "Through strict architectural decoupling, stateless JWT security, IDOR mitigation, and multi-tier testing, MedIntel AI achieves 100% precision on critical drug interactions, "
        "distinguishes chiral stereoisomers, and provides healthcare practitioners and patients with a trustworthy tool for mitigating preventable adverse drug events."
    )

    add_heading_1("5.2 Learning Outcomes")
    add_body_p("The engineering and research efforts undertaken in this project yielded substantial technical and academic learning outcomes:")
    add_bullet_p("Distributed Healthcare Architecture", "Gained deep proficiency in architecting multi-tier distributed microservices connecting React 19, Spring Boot 4, PostgreSQL 17, and FastAPI.")
    add_bullet_p("Local LLM Quantization & Inference", "Mastered low-bit quantization techniques (GGUF format), prompt engineering with ChatML formatting, and CPU vector acceleration using llama-cpp-python.")
    add_bullet_p("Clinical Informatics Standards", "Acquired practical expertise in healthcare interoperability standards, RxNorm concept identifiers (RxCUI), and XML Structured Product Labeling (SPL).")
    add_bullet_p("Enterprise Application Security", "Deepened practical skills in threat modeling, preventing OWASP Top 10 vulnerabilities (privilege escalation, IDOR, sensitive data leaks), and implementing stateless JWT authentication.")
    add_bullet_p("Empirical Performance Optimization", "Learned relational query tuning, compound B-tree indexing, and asynchronous caching strategies to achieve sub-10ms database response times.")

    add_heading_1("5.3 Current Limitations")
    add_body_p(
        "The current deployment requires dedicated CPU resources for local model inference, relies on public federal API rate limits, and is hosted on a single server node. "
        "Furthermore, patient physiological variables such as glomerular filtration rate (eGFR) and liver enzyme panels are not yet automatically ingested from Electronic Health Records (EHR)."
    )

    add_heading_1("5.4 Future Scope")
    add_body_p("Future enhancements planned for MedIntel AI include:")
    add_bullet_p("GPU Acceleration & Cloud Hybrid Scaling", "Integrating NVIDIA TensorRT-LLM and CUDA acceleration to reduce generative explanation latency to under 1.5 seconds, while supporting dynamic failover to private HIPAA-compliant cloud endpoints.")
    add_bullet_p("HL7 FHIR Interoperability", "Implementing Fast Healthcare Interoperability Resources (FHIR) APIs to seamlessly connect MedIntel AI directly with hospital Electronic Medical Record (EMR) systems like Epic and Cerner.")
    add_bullet_p("Pharmacogenomic (PGx) Integration", "Incorporating patient genetic polymorphic data (e.g., CYP2D6 poor metabolizers, HLA-B*5701 hypersensitivity) to provide individualized pharmacogenomic risk stratification.")
    add_bullet_p("Graph Neural Networks for Multi-Drug Regimens", "Developing Graph Neural Network (GNN) architectures to model complex polypharmacy regimens containing 10+ concurrent drugs as molecular interaction graphs, predicting non-linear adverse cascades.")

    doc.add_page_break()

    # ==========================================================================
    # REFERENCES
    # ==========================================================================
    add_chapter_title("REFERENCES")
    refs = [
        "1. Brunton, L. L., Hilal-Dandan, R., & Knollmann, B. C. (2018). Goodman & Gilman's: The Pharmacological Basis of Therapeutics (13th ed.). McGraw-Hill Education.",
        "2. Gonzalez, R. C., & Woods, R. E. (2018). Digital Image Processing (4th ed.). Pearson Education.",
        "3. Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. MIT Press.",
        "4. U.S. Food and Drug Administration. (2026). openFDA Drug Product Labeling API Specification. Retrieved from https://open.fda.gov/apis/drug/label/",
        "5. National Library of Medicine. (2026). DailyMed Structured Product Labeling (SPL) Resources. Retrieved from https://dailymed.nlm.nih.gov/dailymed/",
        "6. National Library of Medicine. (2026). MedlinePlus Connect Web Service Documentation. Retrieved from https://medlineplus.gov/connect/",
        "7. Qwen Team. (2024). Qwen2.5: A Comprehensive Technical Overview of Multilingual Foundation and Instruction-Tuned Models. arXiv preprint arXiv:2409.12191.",
        "8. Geron, A. (2022). Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (3rd ed.). O'Reilly Media.",
        "9. Walls, C. (2022). Spring in Action (6th ed.). Manning Publications.",
        "10. PostgreSQL Global Development Group. (2026). PostgreSQL 17.0 Documentation: Performance Optimization and B-Tree Indexing. Retrieved from https://www.postgresql.org/docs/17/",
        "11. Tiangolo, S. (2024). FastAPI: High Performance Modern Python Web Framework. Retrieved from https://fastapi.tiangolo.com/",
        "12. Fielding, R. T. (2000). Architectural Styles and the Design of Network-based Software Architectures (Doctoral dissertation). University of California, Irvine.",
        "13. World Health Organization. (2019). Medication Safety in Polypharmacy (Technical Report WHO/UHC/SDS/2019.11). Geneva: WHO.",
        "14. Bates, D. W., et al. (2003). Reducing the Frequency of Errors in Medicine Using Information Technology. Journal of the American Medical Informatics Association, 10(2), 99-108.",
        "15. Resnik, P., et al. (2014). Using Information Extraction and Pharmacovigilance to Detect Adverse Drug Reactions. Journal of Biomedical Informatics, 52, 234-245."
    ]
    for r in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.first_line_indent = Inches(-0.4)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(r)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)

    doc.add_page_break()

    # ==========================================================================
    # APPENDIX: API ENDPOINTS & IMPLEMENTATION DETAILS
    # ==========================================================================
    add_chapter_title("APPENDIX\nIMPORTANT API ENDPOINTS & IMPLEMENTATION DETAILS")

    add_heading_1("Appendix A: Core REST API Endpoints Specification")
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
    create_styled_table(doc, ["METHOD", "ENDPOINT PATH", "ACCESS LEVEL", "FUNCTIONAL DESCRIPTION"], api_list, [Inches(1.0), Inches(2.2), Inches(1.2), Inches(2.4)])

    add_heading_1("Appendix B: Key Database Schema Script (V2 Upgrade)")
    add_body_p(
        "The following SQL migration script defines the core relational schema enhancements for provenance tracking, stereochemical linking, "
        "and performance indexing implemented in `medintel_db`:"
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

    # Save DOCX
    output_docx = "MedIntel_AI_Project_Report.docx"
    doc.save(output_docx)
    print(f"Report successfully generated and saved to: {output_docx}")

if __name__ == "__main__":
    create_report()
