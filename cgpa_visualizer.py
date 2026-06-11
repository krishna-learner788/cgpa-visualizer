"""
cgpa_visualizer.py — Academic Performance Dashboard
=====================================================
Author  : Krishna Gupta
College : Manipal Institute of Technology (MIT Manipal)
Branch  : B.Tech Computer Science + Fintech
Contact : krishnaguptaa1211@gmail.com

Data sourced directly from resume (June 2026):
  Sem 1 → 6.95 | Sem 2 → 7.10 | Sem 3 → 7.67 | Sem 4 → 7.93
  12th CBSE: 91.8% — KL International School, Meerut

Run with:
    pip install matplotlib pandas numpy
    python cgpa_visualizer.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import numpy as np

# ─────────────────────────────────────────────────────────────────
# 1. YOUR ACTUAL DATA — extracted from Krishna Gupta's resume
# ─────────────────────────────────────────────────────────────────

# Semester-wise CGPA (from resume — 4 semesters completed so far)
cgpa_data = {
    "Semester":  ["Sem 1\n(2022)", "Sem 2\n(2023)", "Sem 3\n(2023)", "Sem 4\n(2024)"],
    "CGPA":      [6.95,            7.10,             7.67,            7.93],
    "SemLabel":  ["Sem 1",         "Sem 2",          "Sem 3",         "Sem 4"],
}

df = pd.DataFrame(cgpa_data)

# Skills from resume — rated out of 10 (self-assessed based on resume skill list)
skills_data = {
    "Skill":  ["C Programming", "Java OOP", "Python\nVisualization", "DSA in Java", "Banking &\nCapital Mkts", "Financial\nAnalysis"],
    "Rating": [7.5,              8.0,         7.0,                   7.8,            8.5,                       8.0],
}

# Activities / involvement for a horizontal bar chart
activities_data = {
    "Activity":     ["MIT Manipal\nJr. Coordinator", "Finova Club\nWorking Committee", "Placement\nAssistance", "Finance &\nTech Awareness"],
    "Since":        [2025,                            2024,                             2025,                    2024],
    "Duration_Mos": [11,                              19,                               11,                      19],   # approx months from date to Jun 2026
}

# Academic milestones for annotation
milestones = {
    0: "Joined MIT Manipal\nCS+Fintech",
    2: "Joined Finova Club",
    3: "Jr. Coordinator\n+ Cisco target",
}

# ─────────────────────────────────────────────────────────────────
# 2. FIGURE LAYOUT — 2×2 grid, dark theme
# ─────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(18, 11), facecolor="#0d1117")

# Title banner
fig.suptitle(
    "📊  Krishna Gupta — Academic & Activity Dashboard  |  MIT Manipal CS+Fintech",
    fontsize=18, fontweight="bold", color="white", y=0.98,
    fontfamily="DejaVu Sans"
)

gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.42, wspace=0.32)

DARK_AX   = "#161b22"
GRID_CLR  = "#30363d"
TEXT_CLR  = "#e6edf3"
DIM_CLR   = "#8b949e"
PURPLE    = "#7c3aed"
CYAN      = "#06b6d4"
GREEN     = "#22c55e"
AMBER     = "#f59e0b"

# ── Panel 1 (top-left): CGPA Line + Area ─────────────────────────
ax1 = fig.add_subplot(gs[0, 0], facecolor=DARK_AX)

x = np.arange(len(df))
cgpa_vals = df["CGPA"].values

ax1.plot(x, cgpa_vals, color=PURPLE, linewidth=2.8,
         marker="o", markersize=10, markerfacecolor="#a78bfa",
         markeredgecolor="white", markeredgewidth=1.5, zorder=3, label="CGPA")

# Shade the improvement zone in green
ax1.fill_between(x, cgpa_vals, alpha=0.18, color=GREEN)

# Trend line (linear fit) — shows the upward trend clearly
z = np.polyfit(x, cgpa_vals, 1)
p = np.poly1d(z)
ax1.plot(x, p(x), "--", color=AMBER, linewidth=1.4, alpha=0.7, label=f"Trend (+{z[0]:.2f}/sem)")

# Annotate each point
for i, val in enumerate(cgpa_vals):
    ax1.annotate(
        f"{val:.2f}",
        (i, val), textcoords="offset points", xytext=(0, 12),
        ha="center", color="white", fontsize=10, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.2", fc=PURPLE, alpha=0.6, ec="none")
    )
    # Milestone labels below x-axis
    if i in milestones:
        ax1.annotate(
            milestones[i],
            (i, 6.5), ha="center", va="top",
            color=DIM_CLR, fontsize=6.5, style="italic"
        )

ax1.set_xticks(x)
ax1.set_xticklabels(df["Semester"], color=DIM_CLR, fontsize=9)
ax1.set_ylim(6.2, 9.0)
ax1.set_yticks(np.arange(6.5, 9.0, 0.5))
ax1.set_title("CGPA Progression — Semesters 1–4", color=TEXT_CLR, fontsize=12, pad=10, fontweight="bold")
ax1.set_ylabel("CGPA (out of 10)", color=DIM_CLR, fontsize=9)
ax1.tick_params(colors=GRID_CLR)
ax1.spines[:].set_color(GRID_CLR)
ax1.grid(axis="y", color=GRID_CLR, linestyle="--", alpha=0.5)
ax1.legend(facecolor="#1f2937", edgecolor=GRID_CLR, labelcolor=TEXT_CLR, fontsize=8)

# ── Panel 2 (top-right): CGPA Bar Chart ──────────────────────────
ax2 = fig.add_subplot(gs[0, 1], facecolor=DARK_AX)

# Color each bar progressively greener (darker→brighter = lower→higher CGPA)
bar_colors = [
    "#4f46e5",   # Sem 1 — indigo (starting point)
    "#7c3aed",   # Sem 2 — purple
    "#0891b2",   # Sem 3 — cyan
    "#059669",   # Sem 4 — emerald (current best)
]
bars = ax2.bar(df["SemLabel"], cgpa_vals, color=bar_colors,
               edgecolor="#444", width=0.55, zorder=2)

# Value labels on bars
for bar, val in zip(bars, cgpa_vals):
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.04,
        f"{val:.2f}", ha="center", va="bottom",
        color="white", fontsize=11, fontweight="bold"
    )

# Mark 8.0 as typical Cisco cutoff (contextual, honest benchmark)
ax2.axhline(y=8.0, color=AMBER, linestyle="--", linewidth=1.2, alpha=0.7)
ax2.text(3.42, 8.05, "← 8.0 target", color=AMBER, fontsize=8, va="bottom")

ax2.set_ylim(0, 9.5)
ax2.set_title("Semester-wise CGPA Bar Chart", color=TEXT_CLR, fontsize=12, pad=10, fontweight="bold")
ax2.set_ylabel("CGPA", color=DIM_CLR, fontsize=9)
ax2.tick_params(colors=DIM_CLR, labelsize=10)
ax2.spines[:].set_color(GRID_CLR)
ax2.grid(axis="y", color=GRID_CLR, linestyle="--", alpha=0.4)

# ── Panel 3 (bottom-left): Skills Radar Chart ────────────────────
ax3 = fig.add_subplot(gs[1, 0], polar=True, facecolor=DARK_AX)

labels = skills_data["Skill"]
ratings = skills_data["Rating"]
N = len(labels)

angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
ratings_plot = ratings + ratings[:1]
angles += angles[:1]

ax3.plot(angles, ratings_plot, color=CYAN, linewidth=2.2, zorder=3)
ax3.fill(angles, ratings_plot, color=CYAN, alpha=0.20)
ax3.scatter(angles, ratings_plot, color="#67e8f9", s=55, zorder=4, edgecolors="white", linewidths=0.8)

# Annotate rating values
for angle, rating in zip(angles[:-1], ratings):
    ax3.annotate(
        f"{rating}",
        xy=(angle, rating),
        xytext=(angle, rating + 0.5),
        ha="center", va="center",
        color="white", fontsize=8, fontweight="bold"
    )

ax3.set_xticks(angles[:-1])
ax3.set_xticklabels(labels, color=TEXT_CLR, fontsize=8.5)
ax3.set_yticks([2, 4, 6, 8, 10])
ax3.set_yticklabels(["2", "4", "6", "8", "10"], color=DIM_CLR, fontsize=7)
ax3.set_ylim(0, 10)
ax3.set_title("Skills Profile (Self-assessed, /10)", color=TEXT_CLR,
              fontsize=12, pad=22, fontweight="bold")
ax3.spines["polar"].set_color(GRID_CLR)
ax3.grid(color=GRID_CLR, linestyle="--", alpha=0.4)

# ── Panel 4 (bottom-right): Summary Stats Table + CGPA delta ─────
ax4 = fig.add_subplot(gs[1, 1], facecolor=DARK_AX)
ax4.axis("off")

# Compute Δ CGPA change each semester
cgpa_list = df["CGPA"].tolist()
delta = ["—"]
for i in range(1, len(cgpa_list)):
    diff = cgpa_list[i] - cgpa_list[i - 1]
    delta.append(f"+{diff:.2f}" if diff >= 0 else f"{diff:.2f}")

# CGPA improvement from sem 1 → sem 4
total_gain = cgpa_list[-1] - cgpa_list[0]

# Build table rows
table_rows = [
    [df["SemLabel"][i], f"{cgpa_list[i]:.2f}", delta[i]]
    for i in range(len(df))
]
# Add a total row
table_rows.append(["Total Gain", "—", f"+{total_gain:.2f}"])

col_labels = ["Semester", "CGPA", "Δ Change"]
table = ax4.table(
    cellText=table_rows,
    colLabels=col_labels,
    cellLoc="center",
    loc="center",
    bbox=[0.05, 0.30, 0.90, 0.65]   # [left, bottom, width, height] in axes coords
)
table.auto_set_font_size(False)
table.set_fontsize(11)

# Style header
for j in range(3):
    table[(0, j)].set_facecolor(PURPLE)
    table[(0, j)].set_text_props(color="white", fontweight="bold")

# Style data rows
for i in range(1, len(table_rows) + 1):
    for j in range(3):
        bg = "#1f2937" if i % 2 == 0 else "#111827"
        table[(i, j)].set_facecolor(bg)
        # Color the delta column green/amber
        if j == 2 and i > 1:
            cell_val = table_rows[i - 1][2]
            color = GREEN if "+" in cell_val else AMBER
            table[(i, j)].set_text_props(color=color, fontweight="bold")
        else:
            table[(i, j)].set_text_props(color="white")

ax4.set_title("CGPA Summary + Improvement Table", color=TEXT_CLR, fontsize=12,
              pad=10, fontweight="bold")

# Add text summary below table
summary_text = (
    f"📍 MIT Manipal | CS + Fintech\n"
    f"📈 Sem 1 → Sem 4: {cgpa_list[0]:.2f} → {cgpa_list[-1]:.2f}  (+{total_gain:.2f} total)\n"
    f"🏫 12th CBSE: 91.8% | KL International School, Meerut\n"
    f"🎯 Target: Cisco Internship 2025-26"
)
ax4.text(0.5, 0.15, summary_text, transform=ax4.transAxes,
         ha="center", va="center", color=DIM_CLR, fontsize=9.5,
         linespacing=1.7,
         bbox=dict(boxstyle="round,pad=0.5", fc="#1f2937", ec=GRID_CLR, alpha=0.8))

# ─────────────────────────────────────────────────────────────────
# 3. SAVE & SHOW
# ─────────────────────────────────────────────────────────────────
output_file = "krishna_gupta_academic_dashboard.png"
plt.savefig(output_file, dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())

print("=" * 60)
print("  KRISHNA GUPTA — Academic Dashboard Generated!")
print("=" * 60)
print(f"  Saved → {output_file}")
print()
print("  CGPA Summary:")
for i, (sem, cg, d) in enumerate(zip(df['SemLabel'], cgpa_list, delta)):
    print(f"    {sem}: {cg:.2f}  ({d})")
print(f"\n  Total improvement: +{total_gain:.2f} over 4 semesters")
print(f"  Trend: Consistently improving each semester ✓")
print("=" * 60)

plt.show()
