# Student Depression Analytics | Presenter guide

## The story in 15 minutes

| Slide | Time | What to say or show |
|---|---:|---|
| 1 · Context | 1:00 | Lead with the question: in this university sample, how did daytime sleepiness vary with reported depression symptoms? Mention the single university sample in a sentence. |
| 2 · PHQ-9 scores | 1:30 | Point to the screening cutoff and explain what the bars count. About one in four students scored 10 or more. |
| 3 · Dashboard purpose | 1:30 | Explain that viewers can compare score distributions, look for co-occurring symptoms, and see how reported care differs across score bands. |
| 4 · University year | 2:00 | Compare Year 1 and Year 3. Switch to **Median and IQR** to show how the summary answers a different reading task from the full boxplot. |
| 5 · Anxiety walkthrough | 3:30 | Open **Explore data → Anxiety**. Read the full sample, then select **Year 2** and **Male**. The correlation changes from 0.65 (783 paired records) to 0.47 (101). Point out the group size and reset the filters. |
| 6 · Sleepiness and care | 2:30 | After resetting, open **Sleepiness** and switch to **Median and IQR**. Then open **Reported care** and select **Treatment** to focus on one outcome. |
| 7 · Infographic | 1:30 | Show the full sample infographic and read the first and last medians, their group sizes, and the middle-half intervals. |
| 8 · Close | 1:30 | End with a single sentence: in these records, students in higher PHQ-9 bands typically reported more daytime sleepiness. The distributions overlap and these are descriptive results from one university. |

## About charts

### PHQ-9 histogram

- **Question:** How common were higher depression symptom scores in this sample?
- **Read it:** Each bar is one integer PHQ-9 score. The height counts students at that score. The dashed divider and warm-colored bars mark the range from 10 upward.
- **Say it:** 194 of 783 students (24.8%) scored 10 or higher. Ten is a commonly used screening cutoff. The recorded diagnosis field is a separate measure.
- **Why this chart:** Aligned bar heights show the distribution and the position of the threshold in context.

### PHQ-9 × GAD-7 density heatmap

- **Question:** Do higher anxiety scores tend to occur alongside higher depression scores?
- **Read it:** One cell represents an exact score pair. GAD-7 increases left to right and PHQ-9 increases bottom to top. Darker cells contain more students, as shown by the count legend.
- **Say it:** Across 783 paired scores, Spearman ρ is 0.65. Students who ranked higher on one measure tended to rank higher on the other, with variation around that pattern.

### Median daytime sleepiness by PHQ-9 band

- **Question:** Does typical daytime sleepiness differ across the depression symptom score bands?
- **Read it:** Each dot marks the median Epworth score within a PHQ-9 band. The bands run from lowest to highest. The label beneath each band gives the number of students with both usable scores.
- **Say it:** The medians are 4, 4, 6, 8, and 10. The highest band has 53 valid scores and the score-zero band has 19. The chart summarizes typical values. The Explore plot shows how much individual scores vary.

## Explore charts

### A. PHQ-9 by university year

- **Read it:** Horizontal position groups students by university year. The vertical scale is PHQ-9 points. In the boxplot, the line is the median and the box spans the 25th to 75th percentiles. Whiskers extend to the last observations within 1.5 times the IQR and isolated marks represent values beyond the whiskers. Each category has its own sample size.
- **Try it:** In the full sample the medians are 7, 7, 5, and 6 for Years 1–4. Switch to **Median and IQR** to show just the median dot and the middle-half interval. Use **Gender** to show the year comparison within one recorded gender group. The **University year** filter pauses on this tab so you can still compare all years.
- **Interpretation:** The boxes overlap. These are different students across years, so the chart compares year groups at the time of the survey.

### B. PHQ-9 and GAD-7

- **Read it:** The axes and color legend have the same meanings as in the About heatmap. The caption reports Spearman's rank correlation and the number of valid pairs for the filtered sample. A positive value describes a tendency for ranks to rise together. The count legend can rescale when filters change, so use its numbers to compare density.
- **Try it:** Switch to **Individual points** to see where records fall. Equal score pairs overlap, which is where the heatmap helps. In the walkthrough, use **Year 2** and **Male**. The positive association remains visible in that selection, with ρ = 0.47 and n = 101. The full-sample values are 0.65 and 783.
- **Interpretation:** Use the filtered comparison to show how the dashboard supports a question within a subgroup. A difference in descriptive correlations does not establish a statistically reliable difference or an effect of year or gender.

### C. Epworth by PHQ-9 band

- **Read it:** Horizontal position groups students by PHQ-9 band. Vertical position is the Epworth daytime sleepiness score. Read the median, middle half, whiskers, and outliers as in Panel A. The five dashboard bands are 0, 1–4, 5–9, 10–14, and 15+. These bands split out zero and combine all scores of 15 or higher to make the comparison easier to scan.
- **Try it:** With filters reset, switch to **Median and IQR**. Compare 4 in the zero-score group (n = 19) with 10 in the 15+ group (n = 53). Return to **Boxplot** to show the distributions and how the groups overlap.
- **Interpretation:** The median pattern describes this sample. Students within a band have a range of sleepiness scores, and some filtered groups are small.

### D. Reported diagnosis and treatment

- **Read it:** Each row is a PHQ-9 band. Horizontal position is the share answering yes. Circles and squares distinguish the two outcomes. Each label gives the percentage and the number of yes responses divided by the number of valid answers for that outcome. Row totals can exceed a point's denominator when some responses are missing.
- **Try it:** In the full sample, the 15+ group had 14 of 54 report a diagnosis (26%) and 12 of 54 report treatment (22%). Use the **Outcome** dropdown to isolate either series or show both.
- **Interpretation:** The chart describes recorded yes responses. Diagnosis and treatment may occur in the same person, so avoid treating the difference between the two percentages as an estimate of unmet need.

## Infographic

Each row is a PHQ-9 score band. The dot is the median Epworth score and the horizontal line spans the middle 50% of scores. The sample size refers to valid Epworth scores in each band. Call out the increase from 4 to 10 points, then point to overlapping intervals and the smaller groups at the extremes. The graphic makes one takeaway stand on its own with a source, labels, and sample context.

## Design choices to discuss if asked

- Boxplots let viewers compare center, spread, and unusual values on common axes. The median and IQR view prioritizes two summaries for quick comparison.
- A density heatmap counts overlapping discrete score pairs. The points view shows where individual pairs occur.
- Reported care uses position along a common percentage scale, distinct shapes, and direct count labels so color is supplementary.
- The year filter respects the chart's comparison task. Try that behavior live and use **Reset** to return to the full sample.

[Dataset source](https://www.kaggle.com/datasets/shahzadahmad0402/depression-and-anxiety-data) · [PHQ-9 validation paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC1495268/) · [GAD-7 validation paper](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/410326)
