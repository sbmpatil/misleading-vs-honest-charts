"""
make_charts.py
---------------
Recreates the three charts for the "Chart That Satisfies Two Candidates"
discussion post:

  1. candidate_a_truncated_bar.png  - the truncated-axis bar chart (misleading)
  2. candidate_b_oversized_line.png - the oversized-axis line chart (misleading)
  3. honest_redesign.png            - the honest three-panel redesign

HOW TO RUN
----------
1. Make sure Python 3 is installed.
2. Install the one dependency this script needs:
       pip install matplotlib
3. Run the script from a terminal in the folder where you want the images saved:
       python make_charts.py
   (or `python3 make_charts.py` on Mac/Linux)

The three PNG files will be created in the same folder you ran it from.
All the numbers below are a synthetic-but-realistic dataset built to match
the discussion prompt (a city's total crimes from 2019-2025); swap in real
numbers by editing the lists in the DATA section if you want to use your
own figures.
"""

import matplotlib.pyplot as plt

# =================================================================
# DATA  (edit these lists to use real numbers instead)
# =================================================================
years = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
violent = [750, 700, 720, 730, 780, 820, 880]          # violent crimes per year
property_ = [3950, 3850, 3880, 3920, 4020, 4130, 4220]  # property crimes per year
population = [850000, 855000, 860000, 868000, 875000, 883000, 890000]

total = [v + p for v, p in zip(violent, property_)]
rate_per_100k = [t / pop * 100000 for t, pop in zip(total, population)]

pct_change_23_25 = (total[-1] - total[4]) / total[4] * 100
pct_change_rate_23_25 = (rate_per_100k[-1] - rate_per_100k[4]) / rate_per_100k[4] * 100

# =================================================================
# COLORS
# =================================================================
NAVY = "#1f3b57"
RED = "#b3261e"
GRAY = "#6b7280"
LIGHT_GRAY = "#d1d5db"
GOLD = "#c98a1f"

plt.rcParams["font.family"] = "DejaVu Sans"


def make_candidate_a():
    """Truncated y-axis bar chart (4,500-5,200) - exaggerates the increase."""
    fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
    bars = ax.bar(years, total, color=RED, width=0.6)
    ax.set_ylim(4500, 5200)
    ax.set_title("Crime Is Exploding Under This Administration",
                 fontsize=13, fontweight="bold", color=RED)
    ax.set_ylabel("Total Reported Crimes")
    ax.set_xlabel("Year")
    for b, v in zip(bars, total):
        ax.annotate(f"{v:,}", (b.get_x() + b.get_width() / 2, v),
                    textcoords="offset points", xytext=(0, 4),
                    ha="center", fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig("candidate_a_truncated_bar.png")
    plt.close(fig)


def make_candidate_b():
    """Oversized y-axis line chart (0-10,000) - flattens the increase."""
    fig, ax = plt.subplots(figsize=(7, 5), dpi=200)
    ax.plot(years, total, color=NAVY, marker="o", linewidth=2)
    ax.set_ylim(0, 10000)
    ax.set_title("Crime Remains Stable Under This Administration",
                 fontsize=13, fontweight="bold", color=NAVY)
    ax.set_ylabel("Total Reported Crimes")
    ax.set_xlabel("Year")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig("candidate_b_oversized_line.png")
    plt.close(fig)


def make_honest_redesign():
    """Three-panel small-multiples version: totals, per-capita rate, composition."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5), dpi=200)

    # Panel 1: total crimes, zero baseline
    ax = axes[0]
    bars = ax.bar(years, total, color=GRAY, width=0.6)
    for b in bars[4:]:
        b.set_color(GOLD)
    ax.set_ylim(0, 5600)
    ax.set_title("Total Reported Crimes\n(full scale, zero baseline)",
                 fontsize=11, fontweight="bold")
    ax.set_ylabel("Reported Crimes")
    ax.annotate(f"+{pct_change_23_25:.0f}%\n2023–2025", xy=(2025, total[-1]),
                xytext=(2023.3, 5300), fontsize=9, color=GOLD, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GOLD))
    ax.spines[["top", "right"]].set_visible(False)

    # Panel 2: population-adjusted rate, zero baseline
    ax = axes[1]
    ax.plot(years, rate_per_100k, color=NAVY, marker="o", linewidth=2)
    ax.fill_between(years, 0, rate_per_100k, color=NAVY, alpha=0.08)
    ax.set_ylim(0, 650)
    ax.set_title("Crime Rate per 100,000 Residents\n(adjusts for population growth)",
                 fontsize=11, fontweight="bold")
    ax.set_ylabel("Crimes per 100,000 residents")
    ax.axhline(rate_per_100k[0], color=LIGHT_GRAY, linestyle="--", linewidth=1)
    ax.annotate("2019 level", xy=(2019.1, rate_per_100k[0] + 12), fontsize=8, color=GRAY)
    ax.annotate(
        f"{pct_change_rate_23_25:+.1f}% 2023–2025\n(vs. {pct_change_23_25:+.0f}% in raw counts)",
        xy=(2023.2, 590), fontsize=9, color=NAVY)
    ax.spines[["top", "right"]].set_visible(False)

    # Panel 3: composition by crime type (color-encoded, stacked)
    ax = axes[2]
    ax.bar(years, property_, color=GRAY, label="Property crime", width=0.6)
    ax.bar(years, violent, bottom=property_, color=RED, label="Violent crime", width=0.6)
    ax.set_ylim(0, 5600)
    ax.set_title("Composition: Violent vs. Property Crime\n(color-encoded, stacked)",
                 fontsize=11, fontweight="bold")
    ax.set_ylabel("Reported Crimes")
    ax.legend(loc="upper left", fontsize=9, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)

    for ax in axes:
        ax.set_xlabel("Year")
        ax.set_xticks(years)
        ax.set_xticklabels(years, rotation=0)

    fig.suptitle("City Crime, 2019–2025: Full Context, Not Cherry-Picked Axes",
                 fontsize=14, fontweight="bold", y=1.03)
    fig.tight_layout()
    fig.savefig("honest_redesign.png", bbox_inches="tight")
    plt.close(fig)


def main():
    print("Building charts from the dataset below:")
    print(f"  years:            {years}")
    print(f"  total crimes:     {total}")
    print(f"  rate per 100k:    {[round(r, 1) for r in rate_per_100k]}")
    print(f"  % change 2023-2025 (raw counts): {pct_change_23_25:.1f}%")
    print(f"  % change 2023-2025 (per-capita): {pct_change_rate_23_25:.1f}%")

    make_candidate_a()
    print("Saved candidate_a_truncated_bar.png")
    make_candidate_b()
    print("Saved candidate_b_oversized_line.png")
    make_honest_redesign()
    print("Saved honest_redesign.png")
    print("\nDone! All three images are in the current folder.")


if __name__ == "__main__":
    main()
