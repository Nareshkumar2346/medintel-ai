import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_docx_builder_helpers import (
    create_styled_table,
    add_caption
)

def build_preliminary_pages(doc, add_chapter_title, add_body_p):
    # 1. COVER PAGE
    p_cov_sp = doc.add_paragraph()
    p_cov_sp.paragraph_format.space_before = Pt(12)

    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_t1 = p_t1.add_run("MEDINTEL AI  INTELLIGENT DRUG INTERACTION DETECTION AND CLINICAL DECISION SUPPORT SYSTEM REPORT\n")
    r_t1.font.name = 'Times New Roman'
    r_t1.font.size = Pt(16)
    r_t1.font.bold = True
    r_t1.font.color.rgb = RGBColor(15, 23, 42)

    p_sub_type = doc.add_paragraph()
    p_sub_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub_type.paragraph_format.space_after = Pt(24)
    r_st = p_sub_type.add_run("FULL STACK AI & CLINICAL DECISION SUPPORT PROJECT")
    r_st.font.name = 'Times New Roman'
    r_st.font.size = Pt(13)
    r_st.font.bold = True
    r_st.font.color.rgb = RGBColor(31, 78, 121)

    p_sub_by = doc.add_paragraph()
    p_sub_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sb = p_sub_by.add_run("Submitted by\n\n")
    r_sb.font.name = 'Times New Roman'
    r_sb.font.size = Pt(12)
    r_sb.font.italic = True
    r_stu = p_sub_by.add_run("NARESHKUMAR M  717824I141\n\n")
    r_stu.font.name = 'Times New Roman'
    r_stu.font.size = Pt(13)
    r_stu.font.bold = True

    p_deg = doc.add_paragraph()
    p_deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_deg.paragraph_format.space_after = Pt(20)
    r_deg = p_deg.add_run("In partial fulfillment for the award of the degree\nof\nBACHELOR OF TECHNOLOGY\nIN\nARTIFICIAL INTELLIGENCE AND DATA SCIENCE")
    r_deg.font.name = 'Times New Roman'
    r_deg.font.size = Pt(12)
    r_deg.font.bold = True

    # Logo
    logo_path = 'scratch/figures/karpagam_logo.png'
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(8)
        p_logo.paragraph_format.space_after = Pt(12)
        r_logo = p_logo.add_run()
        r_logo.add_picture(logo_path, width=Inches(3.4))

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(8)
    r_inst = p_inst.add_run("KARPAGAM COLLEGE OF ENGINEERING\n(An Autonomous Institution | Affiliated to Anna University, Chennai)\nANNA UNIVERSITY, CHENNAI-600 028\n\nNOVEMBER 2026")
    r_inst.font.name = 'Times New Roman'
    r_inst.font.size = Pt(12)
    r_inst.font.bold = True

    doc.add_page_break()

    # 2. CERTIFICATE PAGE
    if os.path.exists(logo_path):
        p_logo_cert = doc.add_paragraph()
        p_logo_cert.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo_cert.paragraph_format.space_before = Pt(10)
        p_logo_cert.paragraph_format.space_after = Pt(18)
        r_logo_c = p_logo_cert.add_run()
        r_logo_c.add_picture(logo_path, width=Inches(3.2))

    p_cert_title = doc.add_paragraph()
    p_cert_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_title.paragraph_format.space_before = Pt(12)
    p_cert_title.paragraph_format.space_after = Pt(24)
    r_ct = p_cert_title.add_run("CERTIFICATE")
    r_ct.font.name = 'Times New Roman'
    r_ct.font.size = Pt(16)
    r_ct.font.bold = True
    r_ct.font.underline = True

    p_cert_body = doc.add_paragraph()
    p_cert_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cert_body.paragraph_format.line_spacing = 1.3
    p_cert_body.paragraph_format.space_after = Pt(50)
    r_cb = p_cert_body.add_run(
        "This is to certify that the Project Report entitled \"MEDINTEL AI  INTELLIGENT DRUG INTERACTION "
        "DETECTION AND CLINICAL DECISION SUPPORT SYSTEM\" submitted by NARESHKUMAR M (717824I141) is work done "
        "by him and submitted during 2026 - 2027 academic year, in partial fulfillment of the requirements for the "
        "award of the degree of Bachelor of Technology in Artificial Intelligence and Data Science from Karpagam "
        "College of Engineering, affiliated with Anna University, Chennai."
    )
    r_cb.font.name = 'Times New Roman'
    r_cb.font.size = Pt(12)

    # Signature Table
    sig_table = doc.add_table(rows=2, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.rows[0].cells[0].paragraphs[0].text = "Project Guide:\nMs. Hemalatha S, M.E., AP/AD\nAssistant Professor,\nDept. of AI & DS"
    sig_table.rows[0].cells[1].paragraphs[0].text = "Head of the Department:\nDr. G. Vijaya, M.E., Ph.D.\nProfessor & Head,\nDept. of AI & DS"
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
        "First, I would like to thank KARPAGAM COLLEGE OF ENGINEERING for giving me the opportunity to undertake this "
        "Project. Although quite challenging, for me this was a great learning experience. It helped me explore my skills "
        "and increased my technical depth in full-stack cloud engineering, microservices architecture, clinical database design, "
        "and Artificial Intelligence in healthcare."
    )
    add_body_p(
        "It is a moment of immense pride for me to reveal my profound thanks to our respected Principal, "
        "Dr. P. Karthigai Kumar M.E, Ph.D., who happens to be a striving force in all our endeavours."
    )
    add_body_p(
        "I express my sincere thanks to Dr. G. Vijaya M.E, Ph.D., Head of the Department of Artificial Intelligence and "
        "Data Science, for providing world-class computational facilities, lab infrastructure, and constant academic support "
        "throughout the duration of this project."
    )
    add_body_p(
        "I express my sincere thanks to my mentor Ms. Hemalatha S M.E, AP/AD who provided me with the necessary guidance, "
        "technical direction, and constant encouragement throughout every phase of this project."
    )
    add_body_p(
        "Without the help and support of all the mentioned people, I may not have been able to complete this project and learn "
        "different things. I would like to thank all those people for their valuable contribution and proper guidance."
    )
    add_body_p(
        "Finally, I must acknowledge with due respect the constant support, patience, and encouragement of my parents and family members."
    )

    doc.add_page_break()

    # 4. ABSTRACT (Roman Page II)
    add_chapter_title("ABSTRACT")
    add_body_p(
        "Adverse Drug Events (ADEs) triggered by preventable Drug-Drug Interactions (DDIs) constitute a critical clinical "
        "and public health challenge, contributing to hundreds of thousands of avoidable hospitalizations, heightened morbidity, "
        "and substantial healthcare expenditures worldwide. Traditional digital medication management tools suffer from two "
        "severe architectural limitations: legacy clinical decision support systems depend heavily on static, un-curated relational "
        "tables that rapidly become obsolete and generate excessive non-contextual warnings ('alert fatigue'), whereas modern "
        "unconstrained generative artificial intelligence chatbots are susceptible to clinical hallucinations, omit verifiable "
        "prescribing citations, and transmit protected health information (PHI) to third-party public cloud servers."
    )
    add_body_p(
        "To resolve these persistent vulnerabilities, this project presents MedIntel AI, an enterprise-grade, evidence-grounded medication "
        "intelligence and clinical decision support system. MedIntel AI couples an optimized, indexed relational PostgreSQL database "
        "(containing 3,346 master drug entities, 29,939 verified clinical interaction pairs, 56 FDA boxed warnings, 88 contraindications, "
        "and 3,914 RxNorm concept unique identifiers) with an asynchronous, multi-threaded internet retrieval engine that dynamically gathers "
        "authoritative prescribing labeling from the U.S. Food and Drug Administration (openFDA Drug Labeling), National Library of Medicine "
        "(DailyMed Structured Product Labeling), and MedlinePlus Connect. Furthermore, the platform integrates a privacy-preserving, locally "
        "executing Qwen2.5-3B-Instruct large language model quantized to 4-bit precision via GGUF (llama-cpp-python), synthesizing structured "
        "clinical evaluation cards with complete provenance traceability, zero cloud leakage, and sub-10ms deterministic fast-path evaluation."
    )
    add_body_p(
        "The software architecture encompasses a responsive React 19 single-page frontend powered by Vite and Material-UI 9 components; an "
        "enterprise Java 21 Spring Boot 4 REST API enforcing stateless JSON Web Token (JWT) role-based access control and BCrypt credential "
        "encryption; an ACID-compliant PostgreSQL 17/18 persistence tier; and a high-performance asynchronous Python FastAPI microservice. "
        "Empirical evaluation across automated test suites confirms 100% precision on stereochemical enantiomer detection, 7.71 ms symmetric "
        "database lookups, 100% citation coverage, and fail-soft resilience, proving that MedIntel AI establishes a reliable, trustworthy "
        "computational paradigm for clinical pharmacology and patient-centric medication safety."
    )

    doc.add_page_break()
