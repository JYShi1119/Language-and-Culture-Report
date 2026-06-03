import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
import os

# ============================================================
# Common style settings for academic figures
# ============================================================
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.titleweight': 'bold',
    'axes.labelsize': 12,
    'figure.dpi': 200,
    'savefig.dpi': 200,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.2,
})

OUTPUT_DIR = r'D:\SCU\2026Spring\LanguageAndCulture\figures'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================
# FIGURE 1: Hall's High/Low-Context Culture Continuum
# ============================================================
def create_figure1():
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.5)
    ax.axis('off')

    # Title
    ax.text(5, 6.2, "Hall's High-Context / Low-Context Culture Continuum\nand Emoji Usage Patterns in CMC",
            ha='center', va='top', fontsize=15, fontweight='bold', fontfamily='serif')

    # ---- Main spectrum arrow ----
    ax.annotate('', xy=(9.5, 4.2), xytext=(0.5, 4.2),
                arrowprops=dict(arrowstyle='<->', color='#333333', lw=3))

    # Labels
    ax.text(0.5, 4.85, 'HIGH-CONTEXT\nCultures', ha='center', fontsize=12, fontweight='bold',
            color='#C0392B', fontfamily='serif')
    ax.text(5.0, 4.85, 'Moderate /\nHybrid', ha='center', fontsize=9.5, color='#7F8C8D', fontfamily='serif')
    ax.text(9.5, 4.85, 'LOW-CONTEXT\nCultures', ha='center', fontsize=12, fontweight='bold',
            color='#2471A3', fontfamily='serif')

    # Culture markers on spectrum
    cultures_hc = [
        (1.0, 3.8, 'Japan', '#C0392B'),
        (1.8, 3.8, 'China', '#C0392B'),
        (2.45, 3.8, 'Korea', '#C0392B'),
        (3.1, 3.8, 'Arab\nStates', '#E67E22'),
    ]
    cultures_lc = [
        (7.0, 3.8, 'Germany', '#2471A3'),
        (8.0, 3.8, 'UK', '#2471A3'),
        (8.8, 3.8, 'USA', '#2471A3'),
        (9.35, 3.8, 'Scandi-\nnavia', '#2471A3'),
    ]

    for x, y, name, color in cultures_hc + cultures_lc:
        ax.plot(x, 4.2, 'o', color=color, markersize=10, zorder=5)
        ax.text(x, y, name, ha='center', fontsize=7.5, color=color, fontweight='bold', fontfamily='serif')

    # ---- EMOJI USAGE BOX: High-Context side ----
    box_hc = FancyBboxPatch((0.2, 0.8), 3.8, 2.7, boxstyle="round,pad=0.1",
                             facecolor='#FDEDEC', edgecolor='#C0392B', linewidth=2, alpha=0.75, zorder=2)
    ax.add_patch(box_hc)
    ax.text(2.1, 3.2, 'HC Emoji Profile', ha='center', fontsize=10.5, fontweight='bold',
            color='#C0392B', fontfamily='serif')
    hc_bullets = [
        (u'•', 'High frequency / density'),
        (u'•', 'Face-work & hierarchy-sensitive'),
        (u'•', 'Context-dependent illocutionary force'),
        (u'•', 'Compensates for "context deficit"'),
        (u'•', 'Ritualized politeness marker'),
    ]
    for i, (bullet, text) in enumerate(hc_bullets):
        ax.text(0.45, 2.75 - i*0.46, f'{bullet} {text}', fontsize=8.2, color='#922B21', fontfamily='serif')

    # ---- EMOJI USAGE BOX: Low-Context side ----
    box_lc = FancyBboxPatch((6.0, 0.8), 3.8, 2.7, boxstyle="round,pad=0.1",
                             facecolor='#EBF5FB', edgecolor='#2471A3', linewidth=2, alpha=0.75, zorder=2)
    ax.add_patch(box_lc)
    ax.text(7.9, 3.2, 'LC Emoji Profile', ha='center', fontsize=10.5, fontweight='bold',
            color='#2471A3', fontfamily='serif')
    lc_bullets = [
        (u'•', 'Lower frequency / sparser'),
        (u'•', 'Propositional clarity & emphasis'),
        (u'•', 'More literal/iconic processing'),
        (u'•', 'Optional rather than obligatory'),
        (u'•', 'Risk: perceived as unprofessional'),
    ]
    for i, (bullet, text) in enumerate(lc_bullets):
        ax.text(6.25, 2.75 - i*0.46, f'{bullet} {text}', fontsize=8.2, color='#1A5276', fontfamily='serif')

    # ---- Pragmatic Failure zone ----
    ax.annotate('Zone of\nPragmatic\nFailure Risk',
                xy=(5.0, 1.8), fontsize=9.5, ha='center', color='#E74C3C',
                fontweight='bold', fontfamily='serif',
                bbox=dict(boxstyle='round,pad=0.35', facecolor='#FADBD8', edgecolor='#E74C3C', linewidth=2, alpha=0.85))

    # ---- Annotation arrows ----
    ax.annotate('Communication\ngap widens',
                xy=(5.0, 1.15), fontsize=7.5, ha='center', color='#888888',
                fontstyle='italic', fontfamily='serif')

    # Caption
    ax.text(5.0, 0.2,
            'Figure 1. Hall\'s high-/low-context continuum mapped onto emoji usage patterns in CMC.',
            ha='center', fontsize=8.5, fontstyle='italic', color='#555555', fontfamily='serif')

    plt.tight_layout(pad=0.5)
    fig.savefig(os.path.join(OUTPUT_DIR, 'fig1_hall_spectrum.png'), facecolor='white')
    plt.close(fig)
    print("Figure 1 saved.")

# ============================================================
# FIGURE 2: Peircean Semiotic Triangle for Folded Hands Emoji
# ============================================================
def create_figure2():
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.5)
    ax.axis('off')

    # Title
    ax.text(5, 7.2, 'Peircean Semiotic Analysis of the "Folded Hands" Emoji (U+1F64F)',
            ha='center', va='top', fontsize=14.5, fontweight='bold', fontfamily='serif')

    # ---- MAIN TRIANGLE ----
    v_top = (5.0, 6.0)      # SIGN
    v_br = (1.8, 2.8)       # OBJECT
    v_bl = (8.2, 2.8)       # INTERPRETANT

    # Draw triangle with fill
    triangle = plt.Polygon([v_top, v_br, v_bl], fill=True, facecolor='#FEF9E7',
                           edgecolor='#2C3E50', linewidth=2.5, zorder=1, alpha=0.5)
    ax.add_patch(triangle)

    # ---- SIGN vertex (top) ----
    sign_circle = Circle((5.0, 5.9), 0.55, facecolor='#F9E79F', edgecolor='#D4AC0D', linewidth=2.5, zorder=3)
    ax.add_patch(sign_circle)
    ax.text(5.0, 5.9, 'SIGN', fontsize=12, fontweight='bold', ha='center', va='center',
            color='#7D6608', fontfamily='serif')
    ax.text(5.0, 5.25, '"Folded Hands"\nEmoji Glyph', ha='center', fontsize=9, fontweight='bold',
            color='#7D6608', fontfamily='serif')
    # Visual representation: draw two hand shapes as simple arcs
    ax.text(5.0, 5.58, u'☼', fontsize=28, ha='center', va='center', color='#B7950B')  # sun symbol as placeholder

    # ---- OBJECT vertex (bottom right) ----
    obj_box = FancyBboxPatch((0.6, 2.1), 2.4, 1.1, boxstyle="round,pad=0.1",
                              facecolor='#D6EAF8', edgecolor='#2471A3', linewidth=1.8, zorder=3)
    ax.add_patch(obj_box)
    ax.text(1.8, 2.65, 'OBJECT', fontsize=11, fontweight='bold', ha='center',
            color='#1A5276', fontfamily='serif')
    ax.text(1.8, 2.35, 'Physical gesture of\ntwo hands pressed\ntogether', fontsize=8, ha='center',
            color='#1A5276', fontfamily='serif')

    # ---- INTERPRETANT vertex (bottom left) ----
    int_box = FancyBboxPatch((7.0, 2.1), 2.4, 1.1, boxstyle="round,pad=0.1",
                              facecolor='#E8DAEF', edgecolor='#8E44AD', linewidth=1.8, zorder=3)
    ax.add_patch(int_box)
    ax.text(8.2, 2.65, 'INTERPRETANT', fontsize=11, fontweight='bold', ha='center',
            color='#6C3483', fontfamily='serif')
    ax.text(8.2, 2.35, 'Culturally-determined\nmeaning of the\ngesture-in-context', fontsize=8, ha='center',
            color='#6C3483', fontfamily='serif')

    # ---- THREE MODES inside triangle ----
    # ICON
    ax.text(3.3, 4.8, 'ICONIC\nMODE', fontsize=12, fontweight='bold', color='#C0392B', ha='center', fontfamily='serif')
    ax.text(3.3, 4.3, 'Visual resemblance\nto clasped hands\n(underdetermined)', fontsize=7.8, ha='center',
            color='#922B21', fontfamily='serif')
    # Arrow from ICON to edges
    ax.annotate('', xy=(4.4, 5.4), xytext=(3.6, 4.95),
                arrowprops=dict(arrowstyle='->', color='#C0392B', lw=1.2, alpha=0.6))

    # INDEX
    ax.text(6.7, 4.8, 'INDEXICAL\nMODE', fontsize=12, fontweight='bold', color='#1E8449', ha='center', fontfamily='serif')
    ax.text(6.7, 4.3, 'Points to sender\'s\nstance: gratitude,\ndeference, or piety', fontsize=7.8, ha='center',
            color='#145A32', fontfamily='serif')
    ax.annotate('', xy=(5.6, 5.4), xytext=(6.4, 4.95),
                arrowprops=dict(arrowstyle='->', color='#1E8449', lw=1.2, alpha=0.6))

    # SYMBOL
    ax.text(5.0, 3.45, 'SYMBOLIC MODE', fontsize=12, fontweight='bold', color='#6C3483', ha='center', fontfamily='serif')
    ax.text(5.0, 3.05, 'Convention-bound: prayer / namaste /\nthanks / high-five (community-dependent)', fontsize=7.8, ha='center',
            color='#512E5F', fontfamily='serif')

    # ---- CULTURAL VARIATION BOXES ----
    boxes_data = [
        (0.2, 0.2, 3.0, 'Japan / Korea', '#E8F8F5', '#1ABC9C',
         '"Please" / "Thank you"\nRitualized deference\nTransactional politeness'),
        (3.5, 0.2, 3.0, 'India / Thailand', '#FEF9E7', '#F39C12',
         'Namaste / blessing\nSpiritual reverence\nSacralized indexicality'),
        (6.8, 0.2, 3.0, 'USA / Europe', '#EBF5FB', '#3498DB',
         '"Thanks" / high-five\nSecularized usage\nBleached of spirituality'),
    ]

    for x, y, w, title, facecolor, edgecolor, desc in boxes_data:
        box = FancyBboxPatch((x, y), w, 1.5, boxstyle="round,pad=0.08",
                             facecolor=facecolor, edgecolor=edgecolor, linewidth=1.5, alpha=0.8, zorder=1)
        ax.add_patch(box)
        ax.text(x + w/2, y + 1.25, title, ha='center', fontsize=9, fontweight='bold', fontfamily='serif')
        ax.text(x + 0.15, y + 0.7, desc, fontsize=7.5, fontfamily='serif', va='top', color='#444444')

    # Divergent arrows
    ax.annotate('Divergent symbolic\nconventions', xy=(5.0, 0.05),
                fontsize=7.5, ha='center', color='#888888', fontstyle='italic', fontfamily='serif')

    # Caption
    ax.text(5.0, -0.25,
            'Figure 2. Peircean triadic model applied to the "Folded Hands" emoji.',
            ha='center', fontsize=8.5, fontstyle='italic', color='#555555', fontfamily='serif')

    plt.tight_layout(pad=0.5)
    fig.savefig(os.path.join(OUTPUT_DIR, 'fig2_peircean_triangle.png'), facecolor='white')
    plt.close(fig)
    print("Figure 2 saved.")

# ============================================================
# FIGURE 3: Cross-Cultural Emoji Interpretation Matrix
# ============================================================
def create_figure3():
    fig, ax = plt.subplots(figsize=(10, 6.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Title
    ax.text(5, 6.8, 'Cross-Cultural Emoji Interpretation Matrix\nThree Case Studies Across Cultural-Semiotic Communities',
            ha='center', va='top', fontsize=14.5, fontweight='bold', fontfamily='serif')

    # ---- TABLE STRUCTURE ----
    col_x = [0.4, 2.65, 4.9, 7.15]
    col_w = [2.25, 2.25, 2.25, 2.25]
    headers = ['Emoji & Unicode', 'HC / East Asian\nInterpretation', 'LC / Western\nInterpretation', 'Gen Z / Youth\nInterpretation']
    header_colors = ['#F5F5F5', '#FDEDEC', '#EBF5FB', '#E8F8F5']

    for i, (x, w, header, hcolor) in enumerate(zip(col_x, col_w, headers, header_colors)):
        box = FancyBboxPatch((x, 5.5), w, 0.95, boxstyle="round,pad=0.05",
                             facecolor=hcolor, edgecolor='#555555', linewidth=1.5)
        ax.add_patch(box)
        ax.text(x + w/2, 5.975, header, ha='center', va='center', fontsize=9,
                fontweight='bold', fontfamily='serif')

    # Row data — using Unicode code point labels instead of emoji for font safety
    rows = [
        {
            'codepoint': 'U+1F642',
            'name': 'Slightly\nSmiling Face',
            'label': '"Smile"',
            'hc': 'Neutral-positive smile;\nformal distance marker;\nNOT sarcastic',
            'lc': 'Workplace politeness;\nGen X/Boomer: sincere;\nGen Z: passive-aggressive',
            'genz': '"I am not happy"\nSarcasm / suppressed\nfrustration marker'
        },
        {
            'codepoint': 'U+1F64F',
            'name': 'Folded\nHands',
            'label': '"Pray/Thanks"',
            'hc': '"Please" / "Thank you";\nritualized deference;\ntransactional politeness',
            'lc': '"Thanks" / "I\'m grateful";\nhigh-five (youth);\nlargely secularized',
            'genz': 'Casual gratitude;\n"bless up" (slang);\nrarely religious'
        },
        {
            'codepoint': 'U+1F480',
            'name': 'Skull',
            'label': '"Death"',
            'hc': 'Death / danger;\nmorbid / transgressive;\nliteral interpretation',
            'lc': 'Literal (older users);\nmildly humorous danger;\nNOT extreme laughter',
            'genz': '"I\'m dead" = extreme\nlaughter; semiotic\ninversion of mortality'
        },
    ]

    row_h = 1.55
    row_gap = 0.1

    for j, row in enumerate(rows):
        y_top = 5.2 - j * (row_h + row_gap)
        y_center = y_top - row_h / 2

        # Row background
        bg_color = '#FAFAFA' if j % 2 == 0 else '#FFFFFF'
        row_bg = FancyBboxPatch((0.25, y_top - row_h), 9.5, row_h, boxstyle="round,pad=0.05",
                                 facecolor=bg_color, edgecolor='#CCCCCC', linewidth=0.8, zorder=0)
        ax.add_patch(row_bg)

        # Emoji cell — shows codepoint and name instead of actual emoji glyph
        emoji_box = FancyBboxPatch((col_x[0], y_top - row_h), col_w[0], row_h,
                                    boxstyle="round,pad=0.05", facecolor='#FEF9E7',
                                    edgecolor='#D4AC0D', linewidth=1.8)
        ax.add_patch(emoji_box)

        ax.text(col_x[0] + col_w[0]/2, y_center + 0.3, row['codepoint'],
                fontsize=12, ha='center', va='center', fontweight='bold',
                fontfamily='monospace', color='#7D6608')
        ax.text(col_x[0] + col_w[0]/2, y_center - 0.25, row['name'],
                fontsize=8.5, ha='center', va='center', fontweight='bold', fontfamily='serif')
        ax.text(col_x[0] + col_w[0]/2, y_center - 0.58, row['label'],
                fontsize=7.5, ha='center', va='center', fontstyle='italic', fontfamily='serif', color='#888888')

        # Interpretation cells
        interp_keys = ['hc', 'lc', 'genz']
        for i, key in enumerate(interp_keys):
            x = col_x[i + 1]
            ax.text(x + col_w[i+1]/2, y_center, row[key], fontsize=7.8, ha='center', va='center',
                    fontfamily='serif', color='#333333')

    # ---- PRAGMATIC FAILURE ARROWS ----
    arrow_texts = [
        (5.0, 0.88, 'HC sincerity    ← →    LC sarcasm', '#E74C3C'),
        (5.0, 0.52, 'Sacred deference    ← →    Secular thanks', '#E74C3C'),
        (5.0, 0.16, 'Literal death    ← →    Metaphorical laughter', '#E74C3C'),
    ]

    for x, y, text, color in arrow_texts:
        ax.text(x, y, text, ha='center', fontsize=8.5, fontweight='bold',
                color=color, fontfamily='serif',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='#FADBD8', edgecolor=color, linewidth=1.2, alpha=0.85))

    # Caption
    ax.text(5.0, -0.25,
            'Figure 3. Comparative matrix of emoji interpretation across three cultural-semiotic communities.\n'
            'Arrows indicate the primary axes of potential cross-cultural pragmatic failure for each emoji.',
            ha='center', fontsize=8.5, fontstyle='italic', color='#555555', fontfamily='serif')

    plt.tight_layout(pad=0.5)
    fig.savefig(os.path.join(OUTPUT_DIR, 'fig3_interpretation_matrix.png'), facecolor='white')
    plt.close(fig)
    print("Figure 3 saved.")

# ============================================================
# Generate all figures
# ============================================================
if __name__ == '__main__':
    create_figure1()
    create_figure2()
    create_figure3()
    print(f"\nAll figures saved to: {OUTPUT_DIR}")
