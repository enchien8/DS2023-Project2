"""Generate the standalone Project 2 infographic from the cleaned survey records.

Run: python Infographic.py

Presenter notes
---------------
Read the PHQ-9 score groups from top to bottom in order of depression symptom scores.
For each group, the dot marks the median daytime sleepiness score (Epworth)
and the line spans the first and third quartiles. The column on the right
counts students with a valid score for both questionnaires in that group.
Use the dots to compare typical sleepiness and the lines to show overlap.
The histogram adds context by showing how many students scored at each PHQ-9
value and highlighting the common screening threshold of 10.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd
from matplotlib.ticker import MaxNLocator, MultipleLocator

PROJECT_DIR = Path(__file__).resolve().parent
SOURCE_URL = "https://www.kaggle.com/datasets/shahzadahmad0402/depression-and-anxiety-data"
BAND_EDGES = [-1, 0, 4, 9, 14, 27]
SEVERE_BAND = "Severe (15+)"
BAND_LABELS = [
    "None (0)", "Minimal (1–4)", "Mild (5–9)", "Moderate (10–14)", SEVERE_BAND,
]
SEVERE_BAND_NOTE = f"For this project, {SEVERE_BAND} combines PHQ-9 scores 15–19 and 20–27."
PHQ_SCREENING_THRESHOLD = 10
PAPER = "#F5F4EF"
INK = "#142836"
MUTED = "#4A6068"
RULE = "#D9DEDA"
TEAL = "#087E83"
AMBER = "#B45238"


def summarize_sleepiness(records):
    phq_band = pd.cut(records["phq_score"], BAND_EDGES, labels=BAND_LABELS)
    scores_by_band = records["epworth_score"].groupby(phq_band, observed=False)
    return scores_by_band.agg(
        median="median",
        lower_quartile=lambda scores: scores.quantile(0.25),
        upper_quartile=lambda scores: scores.quantile(0.75),
        valid_scores="count",
    )


def draw_phq_histogram(figure, counts):
    histogram = figure.add_axes([0.485, 0.190, 0.433, 0.137], facecolor=PAPER)
    histogram.bar(
        counts.index, counts, width=0.86,
        color=[AMBER if score >= PHQ_SCREENING_THRESHOLD else TEAL for score in counts.index],
    )
    histogram.axvline(
        PHQ_SCREENING_THRESHOLD - 0.5, color=MUTED, linestyle="--", linewidth=1.2,
        label=f"Score of {PHQ_SCREENING_THRESHOLD} or more",
    )
    histogram.set(
        xlim=(-0.6, BAND_EDGES[-1] + 0.6), xticks=[0, 5, 10, 15, 20, 25, 27],
        xlabel="Depression symptom score (PHQ-9)", ylabel="Students",
    )
    histogram.xaxis.label.set_size(10.5)
    histogram.yaxis.label.set_size(10.5)
    histogram.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
    histogram.tick_params(axis="both", length=0, labelsize=9.5)
    histogram.grid(axis="y", color=RULE, linewidth=0.8)
    histogram.set_axisbelow(True)
    for spine in ("top", "right", "left"):
        histogram.spines[spine].set_visible(False)
    histogram.spines["bottom"].set_color(RULE)
    histogram.legend(loc="upper right", frameon=False, fontsize=9, borderaxespad=0.15)


def build_infographic(dataset):
    records = pd.read_csv(dataset)
    summary = summarize_sleepiness(records)
    phq_counts = records["phq_score"].value_counts().reindex(
        range(BAND_EDGES[-1] + 1), fill_value=0,
    )
    phq_total = int(phq_counts.sum())
    screened = int(phq_counts.loc[PHQ_SCREENING_THRESHOLD:].sum())
    with plt.rc_context({
        "font.family": "DejaVu Sans",
        "pdf.fonttype": 42,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
    }):
        figure = plt.figure(figsize=(8.5, 11), facecolor=PAPER)
        left = 0.085
        figure.text(
            left, 0.945, "STUDENT DEPRESSION ANALYTICS",
            fontsize=11, fontweight="bold", color=TEAL,
        )
        figure.text(
            left, 0.915,
            "Daytime sleepiness was higher\nin higher PHQ-9 score groups",
            fontsize=27, fontweight="bold", linespacing=1.10, va="top",
        )
        low_median = summary.iloc[0]["median"]
        high_median = summary.iloc[-1]["median"]
        valid = int(summary["valid_scores"].sum())
        figure.text(
            left, 0.823,
            f"The median Epworth score was {low_median:g} in {BAND_LABELS[0]} and {high_median:g} in {SEVERE_BAND}.\n"
            f"The comparison uses {valid:,} of {len(records):,} University of Lahore undergraduates.",
            fontsize=12, color=MUTED, linespacing=1.45, va="top",
        )

        chart = figure.add_axes([0.305, 0.484, 0.516, 0.249], facecolor=PAPER)
        chart.set_xlim(0, 24)
        chart.set_ylim(len(summary) - 0.5, -0.5)
        chart.set_yticks([])
        chart.xaxis.set_major_locator(MultipleLocator(4))
        chart.tick_params(axis="x", length=3, pad=5, labelsize=10)
        chart.grid(axis="x", color=RULE, linewidth=0.8)
        chart.set_axisbelow(True)
        for spine in ("top", "right", "left"):
            chart.spines[spine].set_visible(False)
        chart.spines["bottom"].set_color(RULE)
        chart.set_xlabel("Daytime sleepiness score (Epworth)", fontsize=11, labelpad=7)

        figure.text(left, 0.750, "Depression score group (PHQ-9)", fontsize=10.5, fontweight="bold")
        figure.text(0.915, 0.750, "Students with both scores", fontsize=10.5, fontweight="bold", ha="right")
        for position, (band, stats) in enumerate(summary.iterrows()):
            color = AMBER if band == BAND_LABELS[-1] else TEAL
            chart.plot(
                [stats["lower_quartile"], stats["upper_quartile"]],
                [position, position],
                color=color, linewidth=4.5, solid_capstyle="round", alpha=0.42, zorder=2,
            )
            chart.scatter(
                stats["median"], position, s=70,
                color=color, edgecolors=PAPER, linewidth=1.2, zorder=3,
            )
            chart.annotate(
                f"{stats['median']:g}", (stats["median"], position),
                xytext=(0, 8), textcoords="offset points", ha="center",
                fontsize=11, fontweight="bold", color=color,
            )
            label_y = figure.transFigure.inverted().transform(chart.transData.transform((0, position)))[1]
            figure.text(left, label_y, band, fontsize=12, fontweight="bold", va="center")
            figure.text(
                0.915, label_y, f"{int(stats['valid_scores']):,}",
                color=MUTED, fontsize=11, ha="right", va="center",
            )

        figure.text(
            left, 0.424, "Dot = median     Line = middle 50% of scores",
            fontsize=10.5, fontweight="bold", color=TEAL,
        )
        figure.text(
            left, 0.400, "The middle ranges overlap for several groups, even as medians rise.",
            fontsize=10.5, color=MUTED,
        )
        figure.add_artist(Line2D([left, 0.918], [0.378, 0.378], color=RULE, linewidth=1))
        figure.text(left, 0.359, "PHQ-9 screening context", fontsize=16, fontweight="bold", va="top")
        figure.text(
            left, 0.321, f"{screened / phq_total:.1%}",
            fontsize=34, fontweight="bold", color=AMBER, va="top",
        )
        figure.text(
            left, 0.264, f"{screened:,} of {phq_total:,} students scored {PHQ_SCREENING_THRESHOLD}+",
            fontsize=11, fontweight="bold", va="top",
        )
        figure.text(
            left, 0.234, f"A score of {PHQ_SCREENING_THRESHOLD} or higher commonly\n"
            "flags symptoms for follow-up.\n"
            "Diagnosis requires a separate assessment.",
            fontsize=10, color=MUTED, linespacing=1.40, va="top",
        )
        figure.text(left, 0.160, "Each bar counts students with that score.", fontsize=9.5, color=MUTED)
        draw_phq_histogram(figure, phq_counts)

        figure.add_artist(Line2D([left, 0.918], [0.140, 0.140], color=RULE, linewidth=1))
        figure.text(
            left, 0.127,
            "Patient Health Questionnaire (PHQ-9) asks how often nine depression symptoms occurred\n"
            "in the past two weeks. Scores range from 0 to 27.\n"
            "Epworth Sleepiness Scale (Epworth) asks how likely someone is to doze in everyday situations.\n"
            "Scores range from 0 to 24. Higher scores indicate greater daytime sleepiness.\n"
            f"{SEVERE_BAND_NOTE}",
            fontsize=9.5, color=MUTED, linespacing=1.3, va="top",
        )
        figure.text(
            left, 0.035, "Source · Depression and Anxiety Data (Kaggle)",
            fontsize=10, color=TEAL, url=SOURCE_URL,
        )
        return figure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data", type=Path, default=PROJECT_DIR / "depression_anxiety_data_cleaned.csv",
        help="Path to the cleaned Project 2 CSV.",
    )
    parser.add_argument(
        "--output", type=Path, default=PROJECT_DIR / "Infographic-draft.pdf",
        help="Destination PDF path.",
    )
    args = parser.parse_args()
    figure = build_infographic(args.data)
    with plt.rc_context({"pdf.fonttype": 42}):
        figure.savefig(
            args.output, format="pdf",
            metadata={
                "Title": "Daytime sleepiness by depression symptom score",
                "Author": "S1 Depression Analytics",
                "Subject": "Project 2 infographic draft",
                "CreationDate": None,
                "ModDate": None,
            },
        )
    plt.close(figure)


if __name__ == "__main__":
    main()
