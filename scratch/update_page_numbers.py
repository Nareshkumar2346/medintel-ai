with open('scratch/generate_medintel_report.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace toc_data
old_toc_block = '''    toc_data = [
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
        ("3. SYSTEM DESIGN AND ARCHITECTURE", "10"),
        ("   3.1 System Architecture", "10"),
        ("   3.2 Overall System Workflow", "10"),
        ("   3.3 Frontend Architecture", "11"),
        ("   3.4 Backend Architecture", "11"),
        ("   3.5 Database Design", "12"),
        ("   3.6 Entity Relationship Diagram", "13"),
        ("   3.7 AI Service Architecture", "13"),
        ("   3.8 API Communication", "14"),
        ("   3.9 Drug Interaction Checking Workflow", "14"),
        ("   3.10 External Medical Evidence Integration", "15"),
        ("4. IMPLEMENTATION AND RESULTS", "17"),
        ("   4.1 Development Environment", "17"),
        ("   4.2 Frontend Implementation", "17"),
        ("   4.3 Backend Implementation", "18"),
        ("   4.4 Database Implementation", "18"),
        ("   4.5 AI Model Integration", "19"),
        ("   4.6 Drug Interaction Checking", "19"),
        ("   4.7 External Evidence Retrieval", "20"),
        ("   4.8 Authentication and Security", "20"),
        ("   4.9 Testing Methodology", "21"),
        ("   4.10 API Testing", "21"),
        ("   4.11 Sample Outputs", "22"),
        ("   4.12 Results and Observations", "22"),
        ("   4.13 Limitations", "24"),
        ("5. CONCLUSION AND FUTURE ENHANCEMENTS", "25"),
        ("   5.1 Conclusion", "25"),
        ("   5.2 Learning Outcomes", "25"),
        ("   5.3 Current Limitations", "25"),
        ("   5.4 Future Scope", "26"),
        ("REFERENCES", "27"),
        ("APPENDIX: API ENDPOINTS & IMPLEMENTATION DETAILS", "28")
    ]'''

new_toc_block = '''    toc_data = [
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
    ]'''

content = content.replace(old_toc_block, new_toc_block)

# Replace figures_list
old_fig_block = '''    figures_list = [
        ("Figure 1.1", "Clinical Adverse Drug Event (ADE) Cascade and Computational Interventions", "1"),
        ("Figure 2.1", "Architectural Continuum: Static Tables vs Pure Cloud LLMs vs Grounded Hybrid", "6"),
        ("Figure 3.1", "Overall MedIntel AI Multi-Tier Enterprise Architecture", "10"),
        ("Figure 3.2", "Level-1 Data Flow Diagram (DFD) for Drug Interaction Safety Checking", "10"),
        ("Figure 3.3", "Relational Entity-Relationship (ER) Schema of PostgreSQL medintel_db", "13"),
        ("Figure 3.4", "Dual-Engine Stereochemistry-Aware Interaction Checking Flowchart", "15"),
        ("Figure 3.5", "Multi-Source Medical Evidence Retrieval & Local LLM Prompt Grounding Pipeline", "16"),
        ("Figure 3.6", "JWT Stateless Authentication & Role-Based Access Control (RBAC) Flowchart", "20"),
        ("Figure 4.1", "Database Entity Distribution & Verified Clinical Interaction Volume", "19"),
        ("Figure 4.2", "Empirical Latency Distribution Across Architectural Subsystems", "22"),
        ("Figure 4.3", "MedIntel AI Production UI Interface & Evaluation Card Component", "24")
    ]'''

new_fig_block = '''    figures_list = [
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
    ]'''

content = content.replace(old_fig_block, new_fig_block)

# Replace tables_list
old_tbl_block = '''    tables_list = [
        ("Table 2.1", "Comparative Analysis of Cytochrome P450 Enzymatic Isoforms in DDIs", "5"),
        ("Table 2.2", "Frontend & UI Design Token Palette (WCAG 2.1 AA Compliant)", "7"),
        ("Table 3.1", "Core PostgreSQL Schema Tables & Storage Architecture", "12"),
        ("Table 3.2", "REST API Communication Contracts Across Architectural Tiers", "14"),
        ("Table 4.1", "Hardware and Software Development Environment Specifications", "17"),
        ("Table 4.2", "Automated Test Suite Summary and Empirical Execution Counts", "21"),
        ("Table 4.3", "Clinical Verification Cases and State Transition Outcomes", "22"),
        ("Table 4.4", "Subsystem Latency Benchmarks and Throughput Measurements", "22"),
        ("Table A.1", "MedIntel AI Core Backend & Microservice REST Endpoints", "28")
    ]'''

new_tbl_block = '''    tables_list = [
        ("Table 2.1", "Comparative Analysis of Cytochrome P450 Enzymatic Isoforms in DDIs", "5"),
        ("Table 2.2", "Frontend & UI Design Token Palette (WCAG 2.1 AA Compliant)", "7"),
        ("Table 3.1", "Core PostgreSQL Schema Tables & Storage Architecture", "11"),
        ("Table 3.2", "REST API Communication Contracts Across Architectural Tiers", "13"),
        ("Table 4.1", "Hardware and Software Development Environment Specifications", "15"),
        ("Table 4.2", "Automated Test Suite Summary and Empirical Execution Counts", "19"),
        ("Table 4.3", "Clinical Verification Cases and State Transition Outcomes", "19"),
        ("Table 4.4", "Subsystem Latency Benchmarks and Throughput Measurements", "20"),
        ("Table A.1", "MedIntel AI Core Backend & Microservice REST Endpoints", "26")
    ]'''

content = content.replace(old_tbl_block, new_tbl_block)

with open('scratch/generate_medintel_report.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated TOC, Figures, and Tables page numbers with exact precision!')
