import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_ml_pipeline_diagram():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.axis('off')

    # Background
    fig.patch.set_facecolor('#FFFFFF')

    # Title
    ax.text(0.5, 0.95, 'MedIntel AI  Machine Learning & Inference Pipeline',
            ha='center', va='top', fontsize=14, fontweight='bold', color='#0F172A')

    # Boxes
    boxes = [
        ('Drug Pair Input\n(Drug A, Drug B)', 0.05, 0.5, 0.16, 0.25, '#E2E8F0', '#334155'),
        ('Entity Normalization\n& Stereochemistry\n(RxNorm / ATC / CID)', 0.25, 0.5, 0.18, 0.25, '#DBEAFE', '#1E40AF'),
        ('Feature Vector\n& Interaction Lookup\n(PostgreSQL B-Tree)', 0.47, 0.5, 0.18, 0.25, '#DCFCE7', '#166534'),
        ('Multi-Source Evidence\n& Context Bundle\n(openFDA / DailyMed)', 0.69, 0.5, 0.18, 0.25, '#FEF3C7', '#B45309'),
        ('Quantized Qwen2.5-3B\nGGUF Model Inference\n(Clinical Guidance)', 0.35, 0.12, 0.32, 0.25, '#F3E8FF', '#6B21A8'),
    ]

    for text, x, y, w, h, bg, border in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03",
                                      facecolor=bg, edgecolor=border, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=9, fontweight='bold', color=border)

    # Arrows
    arrow_props = dict(facecolor='#475569', edgecolor='#475569', width=1.5, headwidth=6, shrink=0.05)
    ax.annotate('', xy=(0.25, 0.625), xytext=(0.21, 0.625), arrowprops=arrow_props)
    ax.annotate('', xy=(0.47, 0.625), xytext=(0.43, 0.625), arrowprops=arrow_props)
    ax.annotate('', xy=(0.69, 0.625), xytext=(0.65, 0.625), arrowprops=arrow_props)

    # Arrow to Qwen
    ax.annotate('', xy=(0.51, 0.37), xytext=(0.56, 0.5), arrowprops=arrow_props)
    ax.annotate('', xy=(0.51, 0.37), xytext=(0.78, 0.5), arrowprops=arrow_props)

    # Output box
    out_rect = patches.FancyBboxPatch((0.75, 0.12), 0.20, 0.25, boxstyle="round,pad=0.02,rounding_size=0.03",
                                      facecolor='#FFE4E6', edgecolor='#BE123C', linewidth=1.5)
    ax.add_patch(out_rect)
    ax.text(0.85, 0.245, 'Clinical Evaluation\nCard & Actionable\nPrescribing Guidance',
            ha='center', va='center', fontsize=9, fontweight='bold', color='#BE123C')
    ax.annotate('', xy=(0.75, 0.245), xytext=(0.67, 0.245), arrowprops=arrow_props)

    plt.tight_layout()
    plt.savefig('scratch/figures/fig6_1_ml_prediction_pipeline.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved fig6_1_ml_prediction_pipeline.png")

def create_sequence_diagram():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    fig.patch.set_facecolor('#FFFFFF')

    ax.text(0.5, 0.96, 'MedIntel AI  End-to-End Interaction Request Sequence',
            ha='center', va='top', fontsize=14, fontweight='bold', color='#0F172A')

    actors = ['User / Browser\n(React 19 SPA)', 'Backend API\n(Spring Boot)', 'Relational DB\n(PostgreSQL)', 'AI Service\n(FastAPI)', 'Evidence APIs\n(FDA / DailyMed)', 'Local LLM\n(Qwen2.5 CPU)']
    x_pos = [0.08, 0.26, 0.44, 0.62, 0.80, 0.94]

    # Draw actor lifelines
    for x, act in zip(x_pos, actors):
        rect = patches.FancyBboxPatch((x - 0.07, 0.82), 0.14, 0.08, boxstyle="round,pad=0.01",
                                      facecolor='#1E40AF', edgecolor='#1E3A8A')
        ax.add_patch(rect)
        ax.text(x, 0.86, act, ha='center', va='center', fontsize=8, fontweight='bold', color='#FFFFFF')
        ax.plot([x, x], [0.10, 0.82], 'k--', lw=1, color='#94A3B8')

    # Draw sequence arrows
    seqs = [
        (0, 1, 0.76, '1. POST /api/interactions/check {drug1, drug2}', '#0284C7'),
        (1, 2, 0.70, '2. SELECT * FROM drug_interactions WHERE...', '#16A34A'),
        (2, 1, 0.64, '3. Return verified DDI & severity', '#16A34A'),
        (1, 3, 0.58, '4. POST /api/ai/interaction/evidence', '#9333EA'),
        (3, 4, 0.52, '5. GET /drug/label.json (openFDA / DailyMed)', '#D97706'),
        (4, 3, 0.46, '6. Return structured SPL evidence bundle', '#D97706'),
        (3, 5, 0.40, '7. Prompt Grounding with GGUF context', '#7C3AED'),
        (5, 3, 0.34, '8. Generated clinical synthesis (markdown)', '#7C3AED'),
        (3, 1, 0.28, '9. Enriched response envelope', '#9333EA'),
        (1, 0, 0.22, '10. Render Evaluation Card with Citations', '#0284C7')
    ]

    for src, dst, y, msg, col in seqs:
        x1, x2 = x_pos[src], x_pos[dst]
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(facecolor=col, edgecolor=col, width=1.2, headwidth=5, shrink=0.02))
        mid_x = (x1 + x2) / 2
        ax.text(mid_x, y + 0.02, msg, ha='center', va='bottom', fontsize=7.5, fontweight='bold', color=col)

    plt.tight_layout()
    plt.savefig('scratch/figures/fig3_8_sequence_diagram.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved fig3_8_sequence_diagram.png")

def create_deployment_diagram():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.axis('off')
    fig.patch.set_facecolor('#FFFFFF')

    ax.text(0.5, 0.95, 'MedIntel AI  Physical & Logical Deployment Topography',
            ha='center', va='top', fontsize=14, fontweight='bold', color='#0F172A')

    nodes = [
        ('Client Tier\nWeb Browser\n(Google Chrome / Edge)', 0.05, 0.45, 0.22, 0.35, '#EFF6FF', '#1D4ED8', 'Port 5174 (Vite Dev Server)\nReact 19 SPA Build\nAxios HTTP Client'),
        ('Application Tier\nSpring Boot 4 Runtime\n(OpenJDK 21 LTS)', 0.37, 0.45, 0.25, 0.35, '#F0FDF4', '#15803D', 'Port 8081 (Tomcat Container)\nSpring Security 6 (JWT Filter)\nHibernate 6 ORM\nFlyway Schema Migrations'),
        ('AI & Data Persistence Tier\nMicroservice & Relational Engine', 0.70, 0.45, 0.26, 0.35, '#FAF5FF', '#7E22CE', 'Port 8000 (FastAPI Uvicorn)\nQwen2.5-3B-Instruct (GGUF CPU)\nPort 5432 (PostgreSQL 17/18)\n37,375 Authoritative Records')
    ]

    for title, x, y, w, h, bg, border, desc in nodes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03",
                                      facecolor=bg, edgecolor=border, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 0.06, title, ha='center', va='top', fontsize=9.5, fontweight='bold', color=border)
        ax.plot([x + 0.02, x + w - 0.02], [y + h - 0.12, y + h - 0.12], color=border, lw=1)
        ax.text(x + w/2, y + 0.11, desc, ha='center', va='center', fontsize=8, color='#334155')

    # Connections
    arrow_props = dict(facecolor='#475569', edgecolor='#475569', width=1.5, headwidth=6, shrink=0.05)
    ax.annotate('', xy=(0.37, 0.625), xytext=(0.27, 0.625), arrowprops=arrow_props)
    ax.text(0.32, 0.65, 'REST/JSON\n(JWT Bearer)', ha='center', va='bottom', fontsize=7.5, color='#475569')

    ax.annotate('', xy=(0.70, 0.625), xytext=(0.62, 0.625), arrowprops=arrow_props)
    ax.text(0.66, 0.65, 'HikariCP / HTTP\nInternal Proxy', ha='center', va='bottom', fontsize=7.5, color='#475569')

    plt.tight_layout()
    plt.savefig('scratch/figures/fig3_9_deployment_architecture.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved fig3_9_deployment_architecture.png")

if __name__ == '__main__':
    create_ml_pipeline_diagram()
    create_sequence_diagram()
    create_deployment_diagram()
