"""Render the Project 2 presentation from the cleaned student records.

Run python Presentation.py beside the cleaned CSV and Infographic.py.
Run times by slide (minutes) are 1, 1.5, 1.5, 2, 3.5, 2.5, 1.5, and 1.5.
"""

import argparse
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
import pandas as pd

from Infographic import BAND_EDGES, BAND_LABELS, SEVERE_BAND, SEVERE_BAND_NOTE, build_infographic


PAPER = "#F5F4EF"
INK = "#142836"
TEAL = "#087E83"
AMBER = "#B45238"
MUTED = "#465E68"
RULE = "#D0D8D7"
WHITE = "#FFFFFF"
TEAM = "Ethan Chien  ·  Will Choi  ·  Rachel Yi  ·  Diana Wang  ·  Maggie Lin"
SOURCE = "Depression and Anxiety Data · Kaggle"
SOURCE_URL = "https://www.kaggle.com/datasets/shahzadahmad0402/depression-and-anxiety-data"
PARTS = ["Context", "Context", "Dashboard purpose", "Dashboard walkthrough",
         "Dashboard walkthrough", "Dashboard walkthrough", "Infographic", "Takeaway"]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.labelcolor": INK,
    "axes.titlecolor": INK,
    "axes.edgecolor": RULE,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.facecolor": PAPER,
    "grid.color": RULE,
    "pdf.fonttype": 42,
    "figure.dpi": 120,
    "savefig.dpi": 165,
})


def slide_text(fig, x, y, content, size=20, color=INK, weight="normal", **kwargs):
    return fig.text(x, y, content, fontsize=size, color=color, fontweight=weight,
                    va="top", linespacing=1.25, **kwargs)


def footer(fig, page, dark=False):
    color = "#D3E6E6" if dark else MUTED
    slide_text(fig, .065, .061, "S1  ·  Student Depression Analytics", 10, color)
    slide_text(fig, .935, .061, f"{page:02d}  /  {len(PARTS):02d}", 10, color, ha="right")


def page(number, title, *, deck_label=True):
    fig = plt.figure(figsize=(13.3333, 7.5), facecolor=PAPER)
    if deck_label:
        slide_text(fig, .065, .935, PARTS[number - 1].upper(), 11, TEAL, "bold")
    slide_text(fig, .065, .878, title, 31, INK, "bold")
    footer(fig, number)
    return fig


def chart_axes(fig, bounds):
    ax = fig.add_axes(bounds)
    ax.tick_params(labelsize=13, length=0, pad=6)
    ax.set_axisbelow(True)
    return ax


def load_data(path):
    data = pd.read_csv(path, keep_default_na=False, na_values=[""])
    for name in ["phq_score", "gad_score", "epworth_score"]:
        data[name] = pd.to_numeric(data[name], errors="coerce")
    data["band"] = pd.cut(data.phq_score, BAND_EDGES, labels=BAND_LABELS)
    return data


def cover():
    fig = plt.figure(figsize=(13.3333, 7.5), facecolor=INK)
    slide_text(fig, .065, .89, "PROJECT 2  /  UNIVERSITY OF LAHORE STUDENT SAMPLE",
               13, "#A8DADB", "bold")
    slide_text(fig, .065, .745, "Student Depression\nAnalytics", 55, WHITE, "bold")
    slide_text(fig, .065, .425, "How do depression symptom scores vary across students,\nand what patterns do they show with anxiety, sleepiness, and care?",
               20, "#D3E6E6")
    slide_text(fig, .065, .17, TEAM, 13, WHITE)
    footer(fig, 1, dark=True)
    return fig


def context(data):
    scores = data.phq_score.dropna()
    hits = int(scores.ge(10).sum())
    fig = page(2, "About one in four scored 10+ on the PHQ-9")
    slide_text(fig, .065, .727, f"{hits / len(scores):.1%}", 65, TEAL, "bold")
    slide_text(fig, .071, .544, f"{hits} of {len(scores)} students", 21, INK, "bold")
    slide_text(fig, .071, .474, "A score of 10 is a common\nscreening threshold. A separate\nassessment establishes diagnosis.",
               16, MUTED)
    slide_text(fig, .071, .228, "One undergraduate sample\nat the University of Lahore.", 15, MUTED)
    ax = chart_axes(fig, [.47, .218, .442, .482])
    counts = scores.value_counts().reindex(range(28), fill_value=0)
    ax.bar(counts.index, counts, width=.85, color=[TEAL if i >= 10 else "#AEC7C7" for i in counts.index])
    ax.axvline(9.5, color=AMBER, linestyle=(0, (4, 3)), linewidth=1.8)
    ax.set_xticks([0, 5, 10, 15, 20, 25])
    ax.set_xlim(-.65, 27.65)
    ax.set_xlabel("Depression symptom score (PHQ-9)", fontsize=14)
    ax.set_ylabel("Student records", fontsize=14)
    ax.grid(axis="y")
    slide_text(fig, .47, .115, SOURCE, 10, MUTED, url=SOURCE_URL)
    return fig


def purpose():
    fig = page(3, "Four questions guide the exploration")
    rows = [
        ("A   Student groups", "How do PHQ-9 scores vary by university year?"),
        ("B   Anxiety", "How closely do anxiety and depression scores move together?"),
        ("C   Daytime sleepiness", "How do Epworth scores vary across PHQ-9 score groups?"),
        ("D   Reported care", "What share of each group reported a diagnosis or treatment?"),
    ]
    for index, (label, question) in enumerate(rows):
        y = .721 - .108 * index
        slide_text(fig, .07, y, label, 16, TEAL, "bold")
        slide_text(fig, .335, y, question, 17)
    slide_text(fig, .07, .293, "Use About for sample-wide findings and Explore for subgroup comparisons.",
               16, MUTED)
    slide_text(fig, .07, .208, "Patient Health Questionnaire (PHQ-9)\n"
               "Generalized Anxiety Disorder scale (GAD-7)\n"
               "Epworth Sleepiness Scale (Epworth)", 13, MUTED)
    return fig


def student_groups(data):
    fig = page(4, "PHQ-9 score distributions overlap by year")
    ax = chart_axes(fig, [.105, .25, .52, .438])
    scores = [group.phq_score.dropna() for _, group in data.groupby("school_year", sort=True)]
    years = list(data.groupby("school_year", sort=True).groups.keys())
    ax.boxplot(scores, patch_artist=True, widths=.58, tick_labels=[
        f"Year {year}\nn = {len(values)}" for year, values in zip(years, scores)
    ], boxprops={"facecolor": "#B6D6D1", "edgecolor": TEAL, "linewidth": 1.5},
        medianprops={"color": INK, "linewidth": 2.4},
        whiskerprops={"color": TEAL, "linewidth": 1.5},
        capprops={"color": TEAL, "linewidth": 1.5},
        flierprops={"marker": "o", "markersize": 3, "markerfacecolor": TEAL, "markeredgecolor": TEAL})
    ax.set_ylim(-.75, 27.5)
    ax.set_yticks([0, 5, 10, 15, 20, 25])
    ax.set_ylabel("Depression symptom score (PHQ-9)", fontsize=14)
    ax.grid(axis="y")
    slide_text(fig, .667, .688, "Panel A  /  Spread", 15, TEAL, "bold")
    slide_text(fig, .667, .626, "Read the middle line for\nthe median and the box\nfor the middle half.", 16)
    slide_text(fig, .667, .442, "Switch to Median + IQR\nto compare centers and\nspreads more directly.", 16)
    slide_text(fig, .667, .260, "Gender narrows the sample.\nAll four years stay visible.", 15, MUTED)
    return fig


def association(data):
    full = data.dropna(subset=["phq_score", "gad_score"])
    subgroup = full[full.school_year.astype(str).eq("2") & full.gender.str.casefold().eq("male")]
    panels = [("All students", full), ("Year 2 · Male", subgroup)]
    fig = page(5, "Anxiety and depression scores move together")
    slide_text(fig, .065, .773, "Panel B demo  →  start with all students, then select Year 2 and Male",
               16, MUTED)
    xedges = np.arange(-.5, 22, 1)
    yedges = np.arange(-.5, 28, 1)
    density = [np.histogram2d(frame.gad_score, frame.phq_score, bins=(xedges, yedges))[0]
               for _, frame in panels]
    max_count = max(counts.max() for counts in density)
    palette = matplotlib.colormaps["GnBu"].copy()
    palette.set_under(PAPER)
    for index, ((label, frame), counts) in enumerate(zip(panels, density)):
        x = .105 + .425 * index
        rho = frame.phq_score.corr(frame.gad_score, method="spearman")
        slide_text(fig, x, .696, f"{label}  ·  ρ = {rho:.2f}  ·  n = {len(frame)}", 16, TEAL, "bold")
        ax = chart_axes(fig, [x, .26, .345, .38])
        im = ax.pcolormesh(xedges, yedges, counts.T, cmap=palette, vmin=1, vmax=max_count)
        ax.set_xticks([0, 5, 10, 15, 20])
        ax.set_yticks([0, 5, 10, 15, 20, 25])
        ax.set_xlabel("Anxiety symptom score (GAD-7)", fontsize=14)
        if index == 0:
            ax.set_ylabel("Depression symptom score (PHQ-9)", fontsize=14)
        else:
            ax.tick_params(labelleft=False)
    cax = fig.add_axes([.896, .26, .012, .38])
    bar = fig.colorbar(im, cax=cax)
    bar.ax.tick_params(labelsize=11, length=0)
    bar.set_label("Records per score pair", fontsize=11)
    slide_text(fig, .105, .14, "The selected group has a smaller positive rank correlation and fewer observations.",
               15, MUTED)
    return fig


def sleep_and_care(data):
    fig = page(6, "Sleepiness and care by PHQ-9 score group")
    sleep = data.groupby("band", observed=False).epworth_score.agg(["median", "count"])
    ax = chart_axes(fig, [.19, .258, .27, .363])
    slide_text(fig, .085, .709, "Panel C  /  Daytime sleepiness", 16, TEAL, "bold")
    slide_text(fig, .085, .646, "Depression score group (PHQ-9)", 12, MUTED)
    for y, (band, row) in enumerate(sleep.iterrows()):
        point_color = AMBER if band == SEVERE_BAND else TEAL
        ax.scatter(row["median"], y, color=point_color, s=95, zorder=3)
        ax.annotate(f'{row["median"]:.0f}', (row["median"], y),
                    xytext=(8, 0), textcoords="offset points", va="center", color=point_color, fontsize=13)
    ax.set_yticks(range(len(BAND_LABELS)), BAND_LABELS)
    ax.invert_yaxis()
    ax.set_xlim(0, 14)
    ax.set_xlabel("Median daytime sleepiness score (Epworth)", fontsize=12)
    ax.grid(axis="x")

    ax = chart_axes(fig, [.668, .258, .245, .363])
    slide_text(fig, .552, .709, "Panel D  /  Reported care", 16, TEAL, "bold")
    slide_text(fig, .552, .646, "Depression score group (PHQ-9)", 12, MUTED)
    outcomes = [("depression_diagnosis", "Diagnosis", TEAL, "o", -.13),
                ("depression_treatment", "Treatment", AMBER, "s", .13)]
    for column, label, color, marker, offset in outcomes:
        answers = data[column].astype("string").str.strip().str.casefold()
        yes = answers.isin(["true", "yes", "1", "1.0"])
        valid = yes | answers.isin(["false", "no", "0", "0.0"])
        rates = yes.groupby(data.band, observed=False).sum() / valid.groupby(data.band, observed=False).sum()
        ax.scatter(rates * 100, np.arange(len(BAND_LABELS)) + offset, s=75, marker=marker,
                   color=color, label=label, zorder=3)
    ax.set_yticks(range(len(BAND_LABELS)), BAND_LABELS)
    ax.invert_yaxis()
    ax.set_xlim(-1, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Share reporting yes (%)", fontsize=13)
    ax.legend(frameon=False, fontsize=12, loc="upper right")
    ax.grid(axis="x")
    slide_text(fig, .085, .160, "Switch views to see medians and spread.", 13, MUTED)
    slide_text(fig, .552, .160, "Choose diagnosis, treatment, or both.", 13, MUTED)
    slide_text(fig, .085, .108, SEVERE_BAND_NOTE, 12, MUTED)
    return fig


def infographic(data, data_path):
    fig = page(7, "Sleepiness rose across PHQ-9 score groups")
    stats = data.groupby("band", observed=False).epworth_score.agg(["median", "count"])
    low, high = stats.loc[BAND_LABELS[0]], stats.loc[SEVERE_BAND]
    slide_text(fig, .065, .713, "The draft infographic follows one pattern\nacross the full sample.", 20)
    slide_text(fig, .065, .55, f"{low['median']:.0f}  →  {high['median']:.0f}", 48, TEAL, "bold")
    slide_text(fig, .07, .424, f"Median daytime sleepiness score\n(Epworth), from {BAND_LABELS[0]} to {SEVERE_BAND}", 18)
    slide_text(fig, .07, .281, f"Valid sleepiness scores\nn = {int(low['count'])} in {BAND_LABELS[0]}  ·  n = {int(high['count'])} in {SEVERE_BAND}",
               14, MUTED)
    slide_text(fig, .07, .163, f"{SEVERE_BAND} combines PHQ-9 scores\n15–19 and 20–27 for this project.", 13, MUTED)

    figure = build_infographic(data_path)
    with BytesIO() as preview:
        figure.savefig(preview, format="png", dpi=180)
        preview.seek(0)
        image = mpimg.imread(preview)
    plt.close(figure)
    ax = fig.add_axes([.596, .12, .321, .647])
    ax.imshow(image)
    ax.set_axis_off()
    return fig


def close():
    fig = page(8, "The range of experiences still matters")
    slide_text(fig, .068, .681, "Students in higher PHQ-9 score groups typically\nreported greater daytime sleepiness.",
               25, TEAL, "bold")
    slide_text(fig, .068, .452, "The sleepiness scores overlap across groups.\nThe pattern describes one undergraduate sample\nand cannot establish cause.",
               22)
    slide_text(fig, .068, .211, "Which view communicates that overlap most clearly?", 17, MUTED)
    return fig


def generate(data_path, output_path, preview_dir=None):
    data = load_data(data_path)
    slides = [
        cover(), context(data), purpose(), student_groups(data), association(data),
        sleep_and_care(data), infographic(data, data_path), close(),
    ]
    with PdfPages(output_path, metadata={"Title": "Student Depression Analytics", "Author": TEAM}) as pdf:
        for number, figure in enumerate(slides, start=1):
            pdf.savefig(figure)
            if preview_dir:
                preview_dir.mkdir(parents=True, exist_ok=True)
                figure.savefig(preview_dir / f"presentation-{number:02d}.png", dpi=95)
            plt.close(figure)


def main():
    folder = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=folder / "depression_anxiety_data_cleaned.csv")
    parser.add_argument("--output", type=Path, default=folder / "Presentation.pdf")
    parser.add_argument("--preview-dir", type=Path)
    args = parser.parse_args()
    generate(args.data, args.output, args.preview_dir)


if __name__ == "__main__":
    main()
