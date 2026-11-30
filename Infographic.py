"""Generate the standalone Project 2 infographic from the cleaned survey records.

Run: python Infographic.py

Presenter notes
---------------
Read the PHQ-9 score groups from top to bottom in order of depression symptom scores.
For each group, the dot marks the median daytime sleepiness score (Epworth)
and the line spans the first and third quartiles. The column on the right
counts students with a valid score for both questionnaires in that group.
Use the dots to compare typical sleepiness and the lines to show overlap.
The result is a descriptive comparison within the supplied student sample.
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MultipleLocator

PROJECT_DIR = Path(__file__).resolve().parent
SOURCE_URL = "https://www.kaggle.com/datasets/shahzadahmad0402/depression-and-anxiety-data"
BAND_EDGES = [-1, 0, 4, 9, 14, 27]
SEVERE_BAND = "Severe (15+)"
BAND_LABELS = [
    "None (0)", "Minimal (1–4)", "Mild (5–9)", "Moderate (10–14)", SEVERE_BAND,
]
SEVERE_BAND_NOTE = f"For this project, {SEVERE_BAND} combines PHQ-9 scores 15–19 and 20–27."
PAPER = "#F5F4EF"
INK = "#142836"
MUTED = "#4A6068"
RULE = "#D9DEDA"
TEAL = "#087E83"
AMBER = "#B45238"


def summarize_sleepiness(dataset):
    records = pd.read_csv(dataset)
    phq_band = pd.cut(records["phq_score"], BAND_EDGES, labels=BAND_LABELS)
    scores_by_band = records["epworth_score"].groupby(phq_band, observed=False)
    summary = scores_by_band.agg(
        median="median",
        lower_quartile=lambda scores: scores.quantile(0.25),
        upper_quartile=lambda scores: scores.quantile(0.75),
        valid_scores="count",
    )
    return len(records), summary


def build_infographic(dataset):
    total_records, summary = summarize_sleepiness(dataset)
    with plt.rc_context({
        "font.family": "DejaVu Sans",
        "pdf.fonttype": 42,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
    }):
        figure = plt.figure(figsize=(8.5, 11), facecolor=PAPER)
        left = 0.085
        figure.text(
            left, 0.925, "STUDENT DEPRESSION ANALYTICS",
            fontsize=11, fontweight="bold", color=TEAL,
        )
        figure.text(
            left, 0.878,
            "Daytime sleepiness was higher\nin higher PHQ-9 score groups",
            fontsize=29, fontweight="bold", linespacing=1.10, va="top",
        )
        low_median = summary.iloc[0]["median"]
        high_median = summary.iloc[-1]["median"]
        valid = int(summary["valid_scores"].sum())
        figure.text(
            left, 0.745,
            f"The median daytime sleepiness score (Epworth) was {low_median:g} in\n"
            f"{BAND_LABELS[0]} and {high_median:g} in {SEVERE_BAND}. The chart uses {valid:,} of {total_records:,}\n"
            "student records with both scores.",
            fontsize=13, color=MUTED, linespacing=1.50, va="top",
        )

        chart = figure.add_axes([0.315, 0.305, 0.515, 0.30], facecolor=PAPER)
        chart.set_xlim(0, 16)
        chart.set_ylim(len(summary) - 0.5, -0.5)
        chart.set_yticks([])
        chart.xaxis.set_major_locator(MultipleLocator(4))
        chart.tick_params(axis="x", length=4, pad=7, labelsize=11)
        chart.grid(axis="x", color=RULE, linewidth=0.8)
        chart.set_axisbelow(True)
        for spine in ("top", "right", "left"):
            chart.spines[spine].set_visible(False)
        chart.spines["bottom"].set_color(RULE)
        chart.set_xlabel("Daytime sleepiness score (Epworth)", fontsize=12, labelpad=10)

        figure.text(left, 0.623, "Depression score group (PHQ-9)", fontsize=10.5, fontweight="bold")
        figure.text(0.912, 0.623, "Valid n", fontsize=10.5, fontweight="bold", ha="right")
        for position, (band, stats) in enumerate(summary.iterrows()):
            color = AMBER if band == BAND_LABELS[-1] else TEAL
            chart.plot(
                [stats["lower_quartile"], stats["upper_quartile"]],
                [position, position],
                color=color, linewidth=4.5, solid_capstyle="round", alpha=0.42, zorder=2,
            )
            chart.scatter(
                stats["median"], position, s=90,
                color=color, edgecolors=PAPER, linewidth=1.2, zorder=3,
            )
            chart.annotate(
                f"{stats['median']:g}", (stats["median"], position),
                xytext=(0, 9), textcoords="offset points", ha="center",
                fontsize=12, fontweight="bold", color=color,
            )
            label_y = 0.605 - (position + 0.5) * 0.30 / len(summary)
            figure.text(left, label_y, band, fontsize=13, fontweight="bold", va="center")
            figure.text(
                0.912, label_y, f"{int(stats['valid_scores']):,}",
                color=MUTED, fontsize=12, ha="right", va="center",
            )

        figure.text(
            left, 0.206, "Dot = median     Line = middle 50% of scores",
            fontsize=11, fontweight="bold", color=TEAL,
        )
        figure.text(
            left, 0.174,
            "The ranges overlap across groups. The pattern describes an association\n"
            "in a single sample of University of Lahore undergraduates.",
            fontsize=11.5, color=MUTED, linespacing=1.45, va="top",
        )
        figure.text(
            left, 0.122,
            f"{SEVERE_BAND_NOTE}\n"
            "Patient Health Questionnaire (PHQ-9) scores reflect reported depression symptoms.\n"
            "Higher Epworth Sleepiness Scale (Epworth) scores indicate greater daytime sleepiness.",
            fontsize=9.5, color=MUTED, linespacing=1.45, va="top",
        )
        figure.text(
            left, 0.052, "Source · Depression and Anxiety Data (Kaggle)",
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
