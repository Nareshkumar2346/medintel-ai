import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs("scratch/figures", exist_ok=True)
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.size'] = 10

# ------------------------------------------------------------------------------
# Figure 1.1: Clinical ADE Cascade and Computational Interventions
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
ax.axis('off')

boxes = [
    ("Patient Presentation\n& Polypharmacy", 0.05, 0.5, 0.16, 0.3, "#EBF3FB", "#1976D2"),
    ("Unscreened Drug-Drug\nCo-administration", 0.28, 0.5, 0.16, 0.3, "#FDEED9", "#E65100"),
    ("Altered Pharmacokinetics\n/ Pharmacodynamics", 0.51, 0.5, 0.16, 0.3, "#FCE4EC", "#C2185B"),
    ("Adverse Drug Event (ADE)\n& Hospitalization", 0.74, 0.5, 0.16, 0.3, "#FFEBEE", "#D32F2F")
]

for label, x, y, w, h, bg, border in boxes:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03", ec=border, fc=bg, lw=2)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, label, ha="center", va="center", weight="bold", color="#1A1A1A", fontsize=9.5)

# Arrows between cascade stages
for i in range(3):
    x_start = boxes[i][1] + boxes[i][3] + 0.03
    x_end = boxes[i+1][1] - 0.03
    ax.annotate("", xy=(x_end, 0.65), xytext=(x_start, 0.65),
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#555555"))

# MedIntel AI Interception Box
rect_ai = patches.FancyBboxPatch((0.24, 0.08), 0.46, 0.25, boxstyle="round,pad=0.03", ec="#2E7D32", fc="#E8F5E9", lw=2.5, linestyle="--")
ax.add_patch(rect_ai)
ax.text(0.47, 0.23, "MedIntel AI Automated Clinical Interception", ha="center", va="center", weight="bold", color="#1B5E20", fontsize=10.5)
ax.text(0.47, 0.14, "Deterministic PostgreSQL DB (7.7ms) + Live FDA/NLM Evidence + Local Privacy-Preserving LLM", ha="center", va="center", color="#2E7D32", fontsize=8.5)

# Interception Arrows
ax.annotate("", xy=(0.36, 0.5), xytext=(0.36, 0.33),
            arrowprops=dict(arrowstyle="->", lw=2, color="#2E7D32", linestyle="-."))
ax.text(0.38, 0.41, "Early Alert", color="#2E7D32", weight="bold", fontsize=8.5)

ax.annotate("", xy=(0.59, 0.5), xytext=(0.59, 0.33),
            arrowprops=dict(arrowstyle="->", lw=2, color="#2E7D32", linestyle="-."))
ax.text(0.61, 0.41, "Actionable Evidence", color="#2E7D32", weight="bold", fontsize=8.5)

plt.tight_layout()
plt.savefig("scratch/figures/fig1_1_ade_pathway.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 2.1: Evolution to Evidence-Grounded Healthcare AI
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.2), dpi=300)
ax.axis('off')

gen_boxes = [
    ("Generation 1:\nStatic Rule Tables", 0.05, 0.45, 0.24, 0.4, "#F5F5F5", "#616161",
     "• Closed relational tables\n• Outdated label revisions\n• High alert fatigue\n• No natural language insights"),
    ("Generation 2:\nPure Cloud LLMs", 0.38, 0.45, 0.24, 0.4, "#FFF3E0", "#FB8C00",
     "• Medical hallucinations\n• Privacy/HIPAA leaks\n• Unverifiable claims\n• Black-box reasoning"),
    ("Generation 3 (MedIntel AI):\nEvidence-Grounded Hybrid", 0.71, 0.45, 0.24, 0.4, "#E8F5E9", "#2E7D32",
     "• Indexed PostgreSQL (7.7ms)\n• Live FDA/DailyMed APIs\n• Local Offline Qwen2.5-3B\n• 100% Provenance Citations")
]

for title, x, y, w, h, bg, border, desc in gen_boxes:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03", ec=border, fc=bg, lw=2)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h - 0.07, title, ha="center", va="center", weight="bold", color="#111111", fontsize=9.5)
    ax.text(x + 0.02, y + 0.16, desc, ha="left", va="center", color="#333333", fontsize=8)

for i in range(2):
    x_s = gen_boxes[i][1] + gen_boxes[i][3] + 0.03
    x_e = gen_boxes[i+1][1] - 0.03
    ax.annotate("", xy=(x_e, 0.65), xytext=(x_s, 0.65),
                arrowprops=dict(arrowstyle="->", lw=2.5, color="#1976D2"))

plt.tight_layout()
plt.savefig("scratch/figures/fig2_1_ai_evolution.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 3.1: MedIntel AI Multi-Tier System Architecture
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)
ax.axis('off')

# Tier 1: Client
rect_client = patches.FancyBboxPatch((0.05, 0.72), 0.9, 0.22, boxstyle="round,pad=0.02", ec="#1976D2", fc="#E3F2FD", lw=2)
ax.add_patch(rect_client)
ax.text(0.5, 0.90, "PRESENTATION TIER — REACT 19 + VITE 7 + MATERIAL-UI (PORT 5173)", ha="center", weight="bold", color="#0D47A1", fontsize=10)
c_items = ["AppShell & Command Palette", "Drug Interaction Checker", "Drug Catalog & Search", "AIChat Assistant (Grounded)", "MyCabinet Patient Manager", "Admin Operations Center"]
for i, item in enumerate(c_items):
    sub_x = 0.07 + (i % 3) * 0.29
    sub_y = 0.81 if i < 3 else 0.74
    r = patches.FancyBboxPatch((sub_x, sub_y), 0.27, 0.06, boxstyle="round,pad=0.01", ec="#90CAF9", fc="#FFFFFF", lw=1.2)
    ax.add_patch(r)
    ax.text(sub_x + 0.135, sub_y + 0.03, item, ha="center", va="center", fontsize=8, color="#1565C0")

# Tier 2: Backend API Gateway
rect_be = patches.FancyBboxPatch((0.05, 0.42), 0.9, 0.23, boxstyle="round,pad=0.02", ec="#388E3C", fc="#E8F5E9", lw=2)
ax.add_patch(rect_be)
ax.text(0.5, 0.61, "BACKEND SERVICES TIER — SPRING BOOT 4.1.0 + JAVA 21 + SPRING SECURITY (PORT 8081)", ha="center", weight="bold", color="#1B5E20", fontsize=10)
be_items = ["Spring Security (JWT RBAC)", "DrugInteractionService (Fast-Path)", "DrugService (Catalog Index)", "UserService & Patient Auth", "AuditLogService (HIPAA Trail)", "Health & Metrics Monitoring"]
for i, item in enumerate(be_items):
    sub_x = 0.07 + (i % 3) * 0.29
    sub_y = 0.52 if i < 3 else 0.45
    r = patches.FancyBboxPatch((sub_x, sub_y), 0.27, 0.06, boxstyle="round,pad=0.01", ec="#A5D6A7", fc="#FFFFFF", lw=1.2)
    ax.add_patch(r)
    ax.text(sub_x + 0.135, sub_y + 0.03, item, ha="center", va="center", fontsize=8, color="#2E7D32")

# Tier 3: Left (Database) & Right (FastAPI AI)
rect_db = patches.FancyBboxPatch((0.05, 0.05), 0.42, 0.30, boxstyle="round,pad=0.02", ec="#7B1FA2", fc="#F3E5F5", lw=2)
ax.add_patch(rect_db)
ax.text(0.26, 0.31, "DATABASE TIER — POSTGRESQL 17", ha="center", weight="bold", color="#4A148C", fontsize=9.5)
ax.text(0.26, 0.26, "Database: medintel_db (Port 5432)", ha="center", color="#6A1B9A", fontsize=8.5)
db_items = "• 3,346 Master Drugs\n• 29,939 Verified Interactions\n• 56 FDA Boxed Warnings\n• 88 Contraindications\n• 3,914 RxNorm / NLM IDs\n• 100% Provenance & Checksums"
ax.text(0.08, 0.15, db_items, ha="left", va="center", color="#333333", fontsize=8)

rect_ai = patches.FancyBboxPatch((0.53, 0.05), 0.42, 0.30, boxstyle="round,pad=0.02", ec="#D84315", fc="#FBE9E7", lw=2)
ax.add_patch(rect_ai)
ax.text(0.74, 0.31, "AI & RETRIEVAL TIER — FASTAPI (PORT 8000)", ha="center", weight="bold", color="#BF360C", fontsize=9.5)
ax.text(0.74, 0.26, "Python 3.12 + Qwen2.5-3B GGUF (CPU)", ha="center", color="#D84315", fontsize=8.5)
ai_items = "• MedicalEvidenceRetriever\n• openFDA Drug Labeling API\n• DailyMed SPL REST Service\n• MedlinePlus Connect Client\n• TTL LRU Evidence Cache\n• GroundedChatService"
ax.text(0.56, 0.15, ai_items, ha="left", va="center", color="#333333", fontsize=8)

# Communication Connectors
ax.annotate("", xy=(0.5, 0.65), xytext=(0.5, 0.72), arrowprops=dict(arrowstyle="<->", lw=2, color="#1976D2"))
ax.text(0.51, 0.68, "HTTPS / REST (JWT)", fontsize=8, color="#1976D2")

ax.annotate("", xy=(0.26, 0.35), xytext=(0.26, 0.42), arrowprops=dict(arrowstyle="<->", lw=2, color="#7B1FA2"))
ax.text(0.12, 0.38, "Hibernate 7 / JDBC", fontsize=8, color="#7B1FA2")

ax.annotate("", xy=(0.74, 0.35), xytext=(0.74, 0.42), arrowprops=dict(arrowstyle="<->", lw=2, color="#D84315"))
ax.text(0.75, 0.38, "REST (Timeout 2.5s/4.0s)", fontsize=8, color="#D84315")

plt.tight_layout()
plt.savefig("scratch/figures/fig3_1_system_architecture.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 3.2: Level 1 Data Flow Diagram (DFD)
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
ax.axis('off')

# External Entities
rect_user = patches.Rectangle((0.02, 0.6), 0.14, 0.25, ec="#1976D2", fc="#BBDEFB", lw=2)
ax.add_patch(rect_user)
ax.text(0.09, 0.72, "Clinical User /\nPharmacist", ha="center", va="center", weight="bold", color="#0D47A1", fontsize=9)

rect_fda = patches.Rectangle((0.84, 0.6), 0.14, 0.25, ec="#D84315", fc="#FFCCBC", lw=2)
ax.add_patch(rect_fda)
ax.text(0.91, 0.72, "Authoritative\nExternal APIs\n(FDA/NLM)", ha="center", va="center", weight="bold", color="#BF360C", fontsize=9)

# Processes (Circles/Rounds)
p1 = patches.Circle((0.32, 0.72), 0.1, ec="#388E3C", fc="#C8E6C9", lw=2)
ax.add_patch(p1)
ax.text(0.32, 0.72, "1.0\nEvaluate\nInteraction", ha="center", va="center", weight="bold", color="#1B5E20", fontsize=8.5)

p2 = patches.Circle((0.68, 0.72), 0.1, ec="#E65100", fc="#FFE0B2", lw=2)
ax.add_patch(p2)
ax.text(0.68, 0.72, "2.0\nRetrieve Live\nEvidence", ha="center", va="center", weight="bold", color="#E65100", fontsize=8.5)

p3 = patches.Circle((0.5, 0.25), 0.1, ec="#512DA8", fc="#D1C4E9", lw=2)
ax.add_patch(p3)
ax.text(0.5, 0.25, "3.0\nSynthesize\nExplanation", ha="center", va="center", weight="bold", color="#311B92", fontsize=8.5)

# Data Stores
ds1 = patches.Rectangle((0.24, 0.20), 0.16, 0.1, ec="#7B1FA2", fc="#F3E5F5", lw=1.5)
ax.add_patch(ds1)
ax.plot([0.24, 0.40], [0.30, 0.30], color="#7B1FA2", lw=1.5)
ax.plot([0.24, 0.40], [0.20, 0.20], color="#7B1FA2", lw=1.5)
ax.text(0.32, 0.25, "D1: medintel_db\n(PostgreSQL)", ha="center", va="center", fontsize=8, color="#4A148C", weight="bold")

# Data Flows
ax.annotate("Query: Drug A, Drug B", xy=(0.22, 0.75), xytext=(0.16, 0.75), arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"), fontsize=7.5)
ax.annotate("Evaluation Card + Alerts", xy=(0.16, 0.69), xytext=(0.22, 0.69), arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"), fontsize=7.5)

ax.annotate("Indexed Query (7.7ms)", xy=(0.30, 0.30), xytext=(0.30, 0.62), arrowprops=dict(arrowstyle="->", lw=1.5, color="#7B1FA2"), fontsize=7.5)
ax.annotate("Verified DDI Match", xy=(0.34, 0.62), xytext=(0.34, 0.30), arrowprops=dict(arrowstyle="->", lw=1.5, color="#7B1FA2"), fontsize=7.5)

ax.annotate("Evidence Request", xy=(0.58, 0.75), xytext=(0.42, 0.75), arrowprops=dict(arrowstyle="->", lw=1.5, color="#E65100"), fontsize=7.5)
ax.annotate("Aggregated Bundle", xy=(0.42, 0.69), xytext=(0.58, 0.69), arrowprops=dict(arrowstyle="->", lw=1.5, color="#E65100"), fontsize=7.5)

ax.annotate("HTTPS GET SPL", xy=(0.84, 0.75), xytext=(0.78, 0.75), arrowprops=dict(arrowstyle="->", lw=1.5, color="#D84315"), fontsize=7.5)
ax.annotate("Official Labeling", xy=(0.78, 0.69), xytext=(0.84, 0.69), arrowprops=dict(arrowstyle="->", lw=1.5, color="#D84315"), fontsize=7.5)

ax.annotate("Context + Prompt", xy=(0.50, 0.35), xytext=(0.50, 0.62), arrowprops=dict(arrowstyle="->", lw=1.5, color="#512DA8"), fontsize=7.5)
ax.annotate("Grounded Answer", xy=(0.46, 0.62), xytext=(0.46, 0.35), arrowprops=dict(arrowstyle="->", lw=1.5, color="#512DA8"), fontsize=7.5)

plt.tight_layout()
plt.savefig("scratch/figures/fig3_2_data_flow_dfd.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 3.3: Entity-Relationship Schema of PostgreSQL medintel_db
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
ax.axis('off')

tables = [
    ("drugs", 0.05, 0.60, 0.25, 0.35, "#E3F2FD", "#1565C0",
     "PK  id: BIGINT\n    drug_name: VARCHAR(255)\n    generic_name: VARCHAR(255)\n    normalized_name: VARCHAR(255)\n    parent_drug_name: VARCHAR(255)\n    rxcui: VARCHAR(100)\n    drug_status: VARCHAR(50)"),
    ("drug_interactions", 0.40, 0.60, 0.28, 0.35, "#E8F5E9", "#2E7D32",
     "PK  id: BIGINT\nFK  drug1_id: BIGINT\nFK  drug2_id: BIGINT\n    drug1: VARCHAR(255)\n    drug2: VARCHAR(255)\n    severity: VARCHAR(50)\n    mechanism: VARCHAR(1000)\nFK  source_id: BIGINT\nFK  dataset_version_id: BIGINT"),
    ("interaction_sources", 0.76, 0.68, 0.20, 0.27, "#FFF3E0", "#E65100",
     "PK  id: BIGINT\n    source_name: VARCHAR(255)\n    source_type: VARCHAR(100)\n    source_url: VARCHAR(500)"),
    ("drug_warnings", 0.05, 0.15, 0.25, 0.32, "#FFEBEE", "#C62828",
     "PK  id: BIGINT\nFK  drug_id: BIGINT\n    warning_type: VARCHAR(100)\n    warning_text: TEXT\n    severity: VARCHAR(50)\nFK  source_id: BIGINT"),
    ("drug_contraindications", 0.38, 0.15, 0.28, 0.32, "#FCE4EC", "#AD1457",
     "PK  id: BIGINT\nFK  drug_id: BIGINT\n    condition: VARCHAR(255)\n    contraindication_text: TEXT\n    severity: VARCHAR(50)\nFK  source_id: BIGINT"),
    ("users", 0.76, 0.15, 0.20, 0.32, "#EDE7F6", "#4527A0",
     "PK  id: BIGINT\n    email: VARCHAR(255)\n    password: VARCHAR(255)\n    full_name: VARCHAR(255)\n    role: VARCHAR(50)")
]

for name, x, y, w, h, bg, border, fields in tables:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01", ec=border, fc=bg, lw=1.8)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h - 0.03, name.upper(), ha="center", weight="bold", color=border, fontsize=9.5)
    ax.text(x + 0.015, y + 0.02, fields, ha="left", va="bottom", fontfamily="monospace", fontsize=7.2, color="#222222")

# Relationships
ax.annotate("", xy=(0.40, 0.77), xytext=(0.30, 0.77), arrowprops=dict(arrowstyle="->", lw=1.8, color="#2E7D32"))
ax.text(0.33, 0.79, "1:N", color="#2E7D32", weight="bold", fontsize=8)

ax.annotate("", xy=(0.68, 0.77), xytext=(0.76, 0.77), arrowprops=dict(arrowstyle="->", lw=1.8, color="#E65100"))
ax.text(0.70, 0.79, "N:1", color="#E65100", weight="bold", fontsize=8)

ax.annotate("", xy=(0.17, 0.47), xytext=(0.17, 0.60), arrowprops=dict(arrowstyle="->", lw=1.8, color="#C62828"))
ax.text(0.18, 0.53, "1:N", color="#C62828", weight="bold", fontsize=8)

ax.annotate("", xy=(0.45, 0.47), xytext=(0.20, 0.60), arrowprops=dict(arrowstyle="->", lw=1.8, color="#AD1457"))
ax.text(0.32, 0.52, "1:N", color="#AD1457", weight="bold", fontsize=8)

plt.tight_layout()
plt.savefig("scratch/figures/fig3_3_er_diagram.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 3.4: Dual-Engine Interaction Checking Workflow
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
ax.axis('off')

steps = [
    ("1. Request Received\n(drug1, drug2)", 0.03, 0.65, 0.16, 0.22, "#E3F2FD", "#1565C0"),
    ("2. Name Normalization\n& Stereochemistry Check", 0.23, 0.65, 0.18, 0.22, "#E8F5E9", "#2E7D32"),
    ("3. Deterministic DB\nSymmetric Lookup", 0.45, 0.65, 0.16, 0.22, "#EDE7F6", "#512DA8"),
    ("4. Live Online Evidence\n(openFDA, DailyMed)", 0.65, 0.65, 0.16, 0.22, "#FFF3E0", "#E65100"),
    ("5. State Machine\nEvaluation", 0.84, 0.65, 0.14, 0.22, "#FFEBEE", "#C62828")
]

for title, x, y, w, h, bg, border in steps:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", ec=border, fc=bg, lw=1.8)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, title, ha="center", va="center", weight="bold", color="#111111", fontsize=8.5)

for i in range(4):
    x_s = steps[i][1] + steps[i][3] + 0.015
    x_e = steps[i+1][1] - 0.015
    ax.annotate("", xy=(x_e, 0.76), xytext=(x_s, 0.76), arrowprops=dict(arrowstyle="->", lw=2, color="#555555"))

# Output States
out_states = [
    ("STEREOCHEMICAL_RELATIONSHIP\n(Enantiomers, e.g., (R)/(S)-warfarin)", 0.05, 0.15, 0.26, 0.3, "#E8F5E9", "#2E7D32"),
    ("INTERACTION_VERIFIED\n(High/Moderate/Low + Boxed Warnings)", 0.37, 0.15, 0.26, 0.3, "#FFEBEE", "#C62828"),
    ("NO_VERIFIED_INTERACTION\n(Both Recognized, No Documented Risk)", 0.69, 0.15, 0.26, 0.3, "#E3F2FD", "#1565C0")
]

for title, x, y, w, h, bg, border in out_states:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", ec=border, fc=bg, lw=1.8)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, title, ha="center", va="center", weight="bold", color="#111111", fontsize=8.5)

ax.annotate("", xy=(0.18, 0.45), xytext=(0.32, 0.65), arrowprops=dict(arrowstyle="->", lw=1.5, color="#2E7D32"))
ax.annotate("", xy=(0.50, 0.45), xytext=(0.91, 0.65), arrowprops=dict(arrowstyle="->", lw=1.5, color="#C62828"))
ax.annotate("", xy=(0.82, 0.45), xytext=(0.91, 0.65), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1565C0"))

plt.tight_layout()
plt.savefig("scratch/figures/fig3_4_ddi_workflow.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 3.5: Multi-Source Medical Evidence Retrieval & LLM Grounding
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.8), dpi=300)
ax.axis('off')

# Client Query
rect_q = patches.FancyBboxPatch((0.03, 0.4), 0.15, 0.35, boxstyle="round,pad=0.02", ec="#1565C0", fc="#E3F2FD", lw=1.8)
ax.add_patch(rect_q)
ax.text(0.105, 0.575, "Clinical Query\n\n'Warfarin bleeding\nrisks with Aspirin'", ha="center", va="center", weight="bold", color="#0D47A1", fontsize=8.5)

# Parallel Retrieval Engines
rect_ret = patches.FancyBboxPatch((0.23, 0.15), 0.24, 0.75, boxstyle="round,pad=0.02", ec="#E65100", fc="#FFF3E0", lw=1.8)
ax.add_patch(rect_ret)
ax.text(0.35, 0.82, "MedicalEvidenceRetriever", ha="center", weight="bold", color="#BF360C", fontsize=9)
apis = ["openFDA Drug Labeling\n(Boxed Warnings, DDIs)", "DailyMed SPL API\n(Official Prescribing Info)", "MedlinePlus Connect\n(Patient Medication Education)", "LRU Evidence Cache\n(TTL 900s, Max 500)"]
for idx, ap in enumerate(apis):
    r = patches.FancyBboxPatch((0.245, 0.66 - idx * 0.16), 0.21, 0.12, boxstyle="round,pad=0.01", ec="#FFA726", fc="#FFFFFF", lw=1.2)
    ax.add_patch(r)
    ax.text(0.35, 0.72 - idx * 0.16, ap, ha="center", va="center", fontsize=7.5, color="#E65100")

# Context Assembler
rect_ctx = patches.FancyBboxPatch((0.52, 0.3), 0.18, 0.45, boxstyle="round,pad=0.02", ec="#388E3C", fc="#E8F5E9", lw=1.8)
ax.add_patch(rect_ctx)
ax.text(0.61, 0.525, "Evidence Context\nAssembler\n\n• Verified Findings\n• Boxed Warnings\n• Source Attribution\n• Strict Prompt Filter", ha="center", va="center", weight="bold", color="#1B5E20", fontsize=8)

# Local LLM
rect_llm = patches.FancyBboxPatch((0.75, 0.25), 0.22, 0.55, boxstyle="round,pad=0.02", ec="#4A148C", fc="#EDE7F6", lw=1.8)
ax.add_patch(rect_llm)
ax.text(0.86, 0.68, "Local AI Engine", ha="center", weight="bold", color="#4A148C", fontsize=9.5)
ax.text(0.86, 0.60, "Qwen2.5-3B-Instruct\n(GGUF Q4_K_M)", ha="center", color="#6A1B9A", weight="bold", fontsize=8.5)
ax.text(0.86, 0.42, "• Zero Cloud Leakage\n• Local CPU Threads: 6\n• Context: 4,096 tokens\n• Provenance Grounded\n• Hallucination-Free", ha="center", va="center", color="#333333", fontsize=7.5)

# Connectors
ax.annotate("", xy=(0.23, 0.575), xytext=(0.18, 0.575), arrowprops=dict(arrowstyle="->", lw=2, color="#1565C0"))
ax.annotate("", xy=(0.52, 0.525), xytext=(0.47, 0.525), arrowprops=dict(arrowstyle="->", lw=2, color="#E65100"))
ax.annotate("", xy=(0.75, 0.525), xytext=(0.70, 0.525), arrowprops=dict(arrowstyle="->", lw=2, color="#388E3C"))

plt.tight_layout()
plt.savefig("scratch/figures/fig3_5_evidence_retrieval_ai.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 3.6: JWT Authentication and RBAC Flowchart
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
ax.axis('off')

auth_nodes = [
    ("User Credentials\n(email, password)", 0.04, 0.55, 0.16, 0.3, "#E3F2FD", "#1565C0"),
    ("BCrypt Password\nVerification", 0.24, 0.55, 0.16, 0.3, "#FFF3E0", "#E65100"),
    ("HMAC-SHA256 Token\nGeneration (256-bit)", 0.44, 0.55, 0.18, 0.3, "#E8F5E9", "#2E7D32"),
    ("Client LocalStorage\nBearer Injection", 0.66, 0.55, 0.16, 0.3, "#EDE7F6", "#512DA8"),
    ("JwtAuthenticationFilter\n& SecurityContext", 0.86, 0.55, 0.12, 0.3, "#FCE4EC", "#C2185B")
]

for title, x, y, w, h, bg, border in auth_nodes:
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", ec=border, fc=bg, lw=1.8)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, title, ha="center", va="center", weight="bold", color="#111111", fontsize=8)

for i in range(4):
    x_s = auth_nodes[i][1] + auth_nodes[i][3] + 0.01
    x_e = auth_nodes[i+1][1] - 0.01
    ax.annotate("", xy=(x_e, 0.70), xytext=(x_s, 0.70), arrowprops=dict(arrowstyle="->", lw=2, color="#555555"))

# RBAC Decisions
r_user = patches.FancyBboxPatch((0.66, 0.10), 0.14, 0.28, boxstyle="round,pad=0.02", ec="#1976D2", fc="#E3F2FD", lw=1.5)
ax.add_patch(r_user)
ax.text(0.73, 0.24, "ROLE_USER\n\n• Interaction Check\n• Medication Cabinet\n• AI Medication Chat\n• History & Profile", ha="center", va="center", fontsize=7.5, color="#0D47A1")

r_admin = patches.FancyBboxPatch((0.84, 0.10), 0.14, 0.28, boxstyle="round,pad=0.02", ec="#C62828", fc="#FFEBEE", lw=1.5)
ax.add_patch(r_admin)
ax.text(0.91, 0.24, "ROLE_ADMIN\n\n• Catalog Mutation\n• User Deletion\n• System Monitoring\n• Audit Log Review", ha="center", va="center", fontsize=7.5, color="#B71C1C")

ax.annotate("", xy=(0.73, 0.38), xytext=(0.88, 0.55), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1976D2"))
ax.annotate("", xy=(0.91, 0.38), xytext=(0.91, 0.55), arrowprops=dict(arrowstyle="->", lw=1.5, color="#C62828"))

plt.tight_layout()
plt.savefig("scratch/figures/fig3_6_jwt_rbac.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 4.1: Database Volume Distribution
# ------------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5), dpi=300)

# Bar chart of verified medical baseline
entities = ['Master Drugs', 'Drug Identifiers', 'FDA Contraindications', 'FDA Boxed Warnings']
counts = [3346, 3914, 88, 56]
colors = ['#1976D2', '#388E3C', '#E65100', '#D32F2F']

bars = ax1.bar(entities, counts, color=colors, width=0.55)
ax1.set_yscale('log')
ax1.set_ylabel('Record Count (Log Scale)', fontsize=9, weight='bold')
ax1.set_title('MedIntel Clinical Entities (PostgreSQL)', fontsize=10, weight='bold')
ax1.grid(axis='y', linestyle='--', alpha=0.6)
for bar in bars:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2.0, yval * 1.15, f'{int(yval):,}', ha='center', va='bottom', fontsize=8.5, weight='bold')

# Pie chart of DDIs by severity
labels = ['Moderate Interaction', 'High / Boxed Warning', 'Minor / Monitoring']
sizes = [24110, 5210, 619]
pie_colors = ['#FFA726', '#EF5350', '#66BB6A']
explode = (0.02, 0.06, 0.02)

ax2.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%', startangle=140, colors=pie_colors, textprops={'fontsize': 8.5})
ax2.set_title('Verified DDI Dataset Distribution (Total: 29,939)', fontsize=10, weight='bold')

plt.tight_layout()
plt.savefig("scratch/figures/fig4_1_database_distribution.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 4.2: Latency Benchmarks Across Architectural Subsystems
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)

subsystems = [
    'Indexed DB DDI Lookup\n(PostgreSQL B-Tree)',
    'Master Drug Search\n(ILIKE Prefix Index)',
    'Detailed Drug Fetch\n(Entity & Identifiers)',
    'Symmetric Pair Lookup\n(Bidirectional Match)',
    'Live Online Evidence\n(openFDA + DailyMed)',
    'Local Qwen2.5-3B LLM\n(CPU 6-Thread Inference)'
]
latencies_ms = [7.71, 12.72, 21.04, 29.72, 1850.0, 45200.0]
bar_colors = ['#2E7D32', '#388E3C', '#43A047', '#4CAF50', '#FB8C00', '#D32F2F']

y_pos = np.arange(len(subsystems))
bars = ax.barh(y_pos, latencies_ms, color=bar_colors, height=0.55)
ax.set_xscale('log')
ax.set_yticks(y_pos)
ax.set_yticklabels(subsystems, fontsize=8.5)
ax.invert_yaxis()
ax.set_xlabel('Execution Latency in Milliseconds (Logarithmic Scale)', fontsize=9, weight='bold')
ax.set_title('Subsystem Latency & Response Time Distribution', fontsize=10, weight='bold')
ax.grid(axis='x', linestyle='--', alpha=0.6)

for bar in bars:
    xval = bar.get_width()
    txt = f"{xval:.2f} ms" if xval < 1000 else f"{xval/1000:.1f} s"
    ax.text(xval * 1.25, bar.get_y() + bar.get_height()/2.0, txt, ha='left', va='center', fontsize=8.5, weight='bold')

plt.tight_layout()
plt.savefig("scratch/figures/fig4_2_latency_benchmarks.png", bbox_inches='tight')
plt.close()

# ------------------------------------------------------------------------------
# Figure 4.3: High-Resolution UI Architecture of Interaction Checker
# ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
ax.axis('off')

# Outer browser container
rect_browser = patches.FancyBboxPatch((0.02, 0.05), 0.96, 0.90, boxstyle="round,pad=0.01", ec="#B0BEC5", fc="#F8FAFC", lw=2)
ax.add_patch(rect_browser)
ax.text(0.05, 0.90, "MedIntel AI — Drug Interaction Checker Interface (Evaluation Card View)", weight="bold", color="#1E293B", fontsize=9.5)

# Input Selector Header
rect_inp = patches.FancyBboxPatch((0.05, 0.74), 0.90, 0.12, boxstyle="round,pad=0.01", ec="#CBD5E1", fc="#FFFFFF", lw=1.2)
ax.add_patch(rect_inp)
ax.text(0.08, 0.81, "Drug 1: Warfarin (Oral Anticoagulant)", fontsize=8.5, weight="bold", color="#0F172A")
ax.text(0.52, 0.81, "Drug 2: Aspirin (Salicylate Antiplatelet)", fontsize=8.5, weight="bold", color="#0F172A")
ax.text(0.08, 0.76, "Catalog Match: ID #3346 | RxCUI: 11289", fontsize=7.5, color="#64748B")
ax.text(0.52, 0.76, "Catalog Match: ID #119 | RxCUI: 1191", fontsize=7.5, color="#64748B")

# Output Card: High Severity
rect_card = patches.FancyBboxPatch((0.05, 0.12), 0.90, 0.58, boxstyle="round,pad=0.01", ec="#EF4444", fc="#FEF2F2", lw=2)
ax.add_patch(rect_card)

# Badge
rect_badge = patches.FancyBboxPatch((0.08, 0.60), 0.42, 0.07, boxstyle="round,pad=0.01", ec="#DC2626", fc="#DC2626", lw=1)
ax.add_patch(rect_badge)
ax.text(0.29, 0.635, "INTERACTION VERIFIED — SEVERITY: HIGH", ha="center", va="center", weight="bold", color="#FFFFFF", fontsize=8)

ax.text(0.08, 0.55, "Clinical Finding: Co-administration with anticoagulants and antiplatelets significantly increases hemorrhage risk.", fontsize=8, weight="bold", color="#991B1B")
ax.text(0.08, 0.50, "Mechanism: Synergistic inhibition of primary platelet aggregation and vitamin K-dependent clotting factors.", fontsize=8, color="#7F1D1D")

# Boxed Warning Section
rect_warn = patches.FancyBboxPatch((0.08, 0.30), 0.84, 0.17, boxstyle="round,pad=0.01", ec="#F87171", fc="#FFFFFF", lw=1)
ax.add_patch(rect_warn)
ax.text(0.10, 0.42, "FDA Boxed Warning: Bleeding Risk", weight="bold", color="#B91C1C", fontsize=8)
ax.text(0.10, 0.35, "Warfarin sodium can cause major or fatal bleeding. Regular INR monitoring required. Concomitant use of\nantiplatelet medications such as Aspirin exacerbates gastrointestinal and systemic bleeding risks.", fontsize=7.5, color="#450A0A")

# Authoritative Citations Footer
ax.text(0.08, 0.24, "Authoritative Sources Consulted & Provenance Verified:", fontsize=8, weight="bold", color="#0F172A")
sources = ["DailyMed (SPL Oct 12, 2026)", "openFDA Safety Warning API", "MedlinePlus Patient Education (NLM)"]
for s_idx, src in enumerate(sources):
    r_src = patches.FancyBboxPatch((0.08 + s_idx * 0.28, 0.15), 0.26, 0.06, boxstyle="round,pad=0.01", ec="#94A3B8", fc="#F1F5F9", lw=1)
    ax.add_patch(r_src)
    ax.text(0.21 + s_idx * 0.28, 0.18, src, ha="center", va="center", fontsize=7, color="#334155")

plt.tight_layout()
plt.savefig("scratch/figures/fig4_3_ui_interaction_card.png", bbox_inches='tight')
plt.close()

print("All 9 report figures successfully generated in scratch/figures/!")
