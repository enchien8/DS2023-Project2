# Student Depression Analytics | Presenter guide

**Opening question:** How do reported depression symptoms vary across student groups within the sample set, and how does symptom severity relate to anxiety, daytime sleepiness, and reported depression diagnosis and treatment?

**One sentence to remember:** In this sample, the median daytime sleepiness score was 4 points in the two lowest PHQ-9 bands and reached 10 points in the **Severe (15+)** band. Individual scores overlapped across groups.

Use the talk track for rehearsal and the reference tables for questions. The [eight slides](Presentation.pdf), [dashboard](Dashboard.ipynb), and [infographic draft](Infographic-draft.pdf) follow the same story.

## 15-minute run of show

Aim to finish the prepared material around **13:00**. Keep the remaining two minutes for switching views, a slower explanation, or a question.

| Elapsed | Slide | What to show | Suggested handoff |
|---:|---|---|---|
| 0:00–0:45 | 1 · Student Depression Analytics | State the question and preview the main finding | Speaker 1 |
| 0:45–2:00 | 2 · About one in four scored 10+ on the PHQ-9 | Read the histogram and explain the screening threshold | Speaker 1 |
| 2:00–3:00 | 3 · Four questions guide the exploration | Describe what a viewer can accomplish in About and Explore | Speaker 2 |
| 3:00–4:30 | 4 · PHQ-9 score distributions overlap by year | Read two boxes, then show **Median and middle half** if time allows | Speaker 2 |
| 4:30–7:30 | 5 · Anxiety and depression scores move together | Run the full sample → Year 2 male subgroup → reset demo | Speaker 3 |
| 7:30–9:45 | 6 · Sleepiness and care by PHQ-9 score group | Compare sleepiness bands and read one care numerator and denominator | Speaker 4 |
| 9:45–11:30 | 7 · Sleepiness rose across PHQ-9 score groups | Show the infographic and read two interval endpoints | Speaker 5 |
| 11:30–13:00 | 8 · The range of experiences still matters | Give the takeaway and explain what the overlap means | Speaker 5 |

## Slide-by-slide talk track

### 1 · Student Depression Analytics

> We wanted to understand what tends to accompany higher depression symptom scores in a university sample. When we compared students across depression score bands, daytime sleepiness stood out. The median sleepiness score was 4 in the two lowest bands and 10 in the **Severe (15+)** band, though students within each band had a range of experiences. We’ll use the dashboard to show how we reach that comparison and how the picture changes when we focus on a subgroup.

**Context if asked.** The project describes 783 undergraduate student records from a University of Lahore sample. Each row represents a student. Say this once to set the scope. The presentation can then focus on the findings.

### 2 · About one in four scored 10+ on the PHQ-9

> Start with the horizontal axis. Each bar corresponds to one depression symptom score (PHQ-9), and its height is the number of students who scored exactly that value. The dashed line marks where scores of 10 or higher begin. Across those bars, there are 194 out of 783 students, or 24.8%. Ten is a common screening threshold. A diagnosis requires a separate assessment. This histogram also shows how much information a single threshold leaves out. Many students scored near it, and the distribution continues across both sides.

**Point to:** The bar at 4 is the tallest, with 89 students. The full sample median is 6 and the middle half spans 4–9. Read either of these if someone asks what a typical score looked like.

**Transition:** “Now we can ask whether those score patterns look similar from one student group to another.”

### 3 · Four questions guide the exploration

> The Overview starts with our research question and shows one sample-wide chart for each part of it. We compare PHQ-9 scores across university years, examine the relationship with anxiety scores, compare daytime sleepiness across PHQ-9 groups, and compare the shares reporting depression diagnosis and treatment. The data section explains the questionnaires and shows the overall PHQ-9 distribution. In Explore, we can filter to a subgroup or change how a chart displays the data. For example, a university year filter can focus the anxiety comparison on a single year.

**Name the user task in plain language:** Compare groups, assess an association, compare distributions, or read proportions. Use the appropriate course terms if asked about the visual design.

### 4 · PHQ-9 score distributions overlap by year

> Here the horizontal axis shows Years 1 through 4 of university, and the vertical axis shows PHQ-9 scores. The line inside a box is the median. The box runs from the 25th to the 75th percentile, so it contains the middle half of scores. Year 1 has a median of 7 and a middle half from 4 to 10. Year 3 has a median of 5 and a middle half from 3 to 9. You can see a difference in the centers, and you can also see that the middle halves overlap substantially. The year labels count the students in each group. These are comparisons among year groups at the time of the survey.

**If demonstrating:** In **Explore data → Student groups**, leave **Compare by** on **University year** and change **View** to **Median and middle half**. The plot now emphasizes the dot for the median and the line for the middle half. Leave **Gender** at **All genders** for the numbers shown on the slide. To compare gender on the same chart, switch **Compare by** to **Gender**. That pauses the gender filter and lets you select a university year.

**Transition:** “Year alone gives us an incomplete picture. Next we’ll look at a different question within one specific year and gender group.”

### 5 · Anxiety and depression scores move together

> Read this heatmap from left to right for anxiety scores and from bottom to top for depression scores. Each square is one exact combination of scores. Darker squares contain more student records. In the full sample, Spearman’s rho is 0.65 across 783 paired scores. In plain language, students who rank higher on one symptom scale often rank higher on the other.
>
> Now we’ll ask whether a positive relationship is still visible among male students in Year 2. When we apply both filters, the size of the selection drops to 101 and rho changes to 0.47. The relationship is still positive in this selection. The two values summarize different groups, with much less information in the smaller one. We use them to describe the pattern that viewers can explore.

**Use this exact sequence live:**

1. Open the dashboard, choose **Explore data**, then select **Anxiety**. Choose **Reset** if you have practiced in this same session. Confirm the **Density heatmap** view and read **ρ = 0.65, n = 783**.
2. Select **Year 2** and **Male**. Allow the chart and caption to refresh. Read **ρ = 0.47, n = 101** and point to the score axes.
3. If time allows, choose **Individual points**, then return to **Density heatmap**. Several students can share one exact score pair, so the point view can conceal overlap. The heatmap groups those repeated points into a count.
4. Hit **Reset** and confirm the full sample before switching to the next chart.

**Point to one cell:** In the full sample, the cell at GAD-7 = 4 and PHQ-9 = 4 contains 18 students. This makes the color scale concrete before you discuss rho.

**If the dashboard is slow:** Stay on slide 5. The two heatmaps show the same full sample and subgroup, with a shared scale for counts. On the live dashboard, the count scale can adjust to each selection. Use the legend for absolute counts in either view.

### 6 · Sleepiness and care by PHQ-9 score group

> The left side summarizes sleepiness by PHQ-9 band. The Epworth Sleepiness Scale measures reported daytime sleepiness. Higher scores indicate more sleepiness. The median is 4 in both low score bands, then 6, 8, and 10 in ascending bands. The sleepiness tab lets us go from that summary to a boxplot. That matters because the boxes show variation within each group. Even when one group has a higher center, many students can have similar scores across bands.
>
> The right side answers a different question. Read each row as a PHQ-9 band and each point as the percentage who answered yes to one outcome. In the Severe (15+) group, 14 out of 54 reported a depression diagnosis, about 26%. Twelve out of 54 reported treatment, about 22%. The labels give the count and denominator for each response. Some students may appear in both measures, and the survey gives us limited information about how the two responses relate.

**Live move:** Open **Sleepiness** with the filters reset, then switch between **Boxplot** and **Median and middle half**. Open **Reported care**, select **Treatment**, and read the Severe (15+) point. Return to **Both** if asked to compare within a band.

**Why reset between tabs?** The filters persist. The Year 2 male selection has 2 valid Epworth scores in the zero band and 5 in the Severe (15+) band. The headline values describe the full sample.

**Keep denominators straight.** The Severe (15+) band contains 54 students. It has 53 valid Epworth scores and 54 valid responses for each care question. Use the denominator printed next to the statistic you are describing.

### 7 · Sleepiness rose across PHQ-9 score groups

> The infographic is built around one question: how does typical daytime sleepiness differ across depression symptom bands? Start with the first row. The dot is the median of 4, the line spans the middle half from 1 to 6.5, and 19 students contributed valid scores. In the Severe (15+) row, the median is 10, the middle half spans 7 to 13, and 53 students contributed. The common horizontal scale lets a reader compare the centers and intervals across all five rows. The middle bands make the pattern visible, and their intervals show how scores can overlap even as the medians move higher.

**If showing the standalone PDF:** Point to the legend, the source, and the valid sample counts. The chart uses 773 records with both PHQ-9 and Epworth scores. The full dashboard sample contains 783 records.

### 8 · The range of experiences still matters

> Across this sample, higher PHQ-9 bands generally had higher typical daytime sleepiness. The pattern is visible in the medians, and the spread of the scores shows why it would be too simple to predict one student’s sleepiness from their depression score. Our evidence comes from a single university sample with one record per student. For example, the observed Epworth ranges are 0–11 and 1–24 in the two extreme bands. The result gives us a relationship to investigate further.

**If there’s time for feedback:** “Was the median and middle-half view enough to communicate the overlap, or would you want to see the full boxplots as well?” This asks for feedback that can guide the final infographic revision.

## Questionnaire names

| Questionnaire | Score label | Range |
|---|---|---:|
| Patient Health Questionnaire (PHQ-9) | Depression symptom score (PHQ-9) | 0–27 |
| Generalized Anxiety Disorder scale (GAD-7) | Anxiety symptom score (GAD-7) | 0–21 |
| Epworth Sleepiness Scale (Epworth) | Daytime sleepiness score (Epworth) | 0–24 |

Use these names for the measures. The named score groups are **None (0)**, **Minimal (1–4)**, **Mild (5–9)**, **Moderate (10–14)**, and **Severe (15+)**. The presentation reference notebook’s Figure 7 uses numeric labels, including **15+**.

## Chart reference

### What each graph shows and why the design fits

| Graph | Marks and channels | What to point out | Control or reading detail |
|---|---|---|---|
| Overview · PHQ-9 by university year | Boxplots share a common depression symptom score scale. | The median was 7 in Years 1 and 2, 5 in Year 3, and 6 in Year 4. | Group distributions overlap. |
| Overview · PHQ-9 and GAD-7 | A grid of score pairs, with color intensity showing count. | Higher PHQ-9 scores tend to occur at higher GAD-7 scores. | Read Spearman’s rho of 0.65 alongside the pattern across all 783 pairs. |
| Overview · Epworth medians | Each dot gives the median, the line spans the middle half, and n counts paired scores. | The first two bands tie at 4 and the Severe (15+) band reaches 10. | The Sleepiness tab lets viewers switch to a boxplot or filter the sample. |
| Overview · Reported diagnosis and treatment | Two point marks compare percentages on a common scale. | In the Severe (15+) group, 14 of 54 reported diagnosis and 12 of 54 reported treatment. | Each share uses the valid responses to that question. |
| Overview · PHQ-9 histogram | Bars at integer scores, with height giving student counts. Color highlights the 10+ range. | The most common score was 4. The threshold splits the distribution at 10. | Read counts from the vertical axis and the 24.8% from its printed summary. |
| Explore A · PHQ-9 by university year | Four distributions share one score scale. Boxes compare the center and middle half. | Years 1 and 2 both have median 7. Year 3 has median 5, with substantial overlap. | **Gender** changes the records. **Median and middle half** emphasizes the summary. The year filter pauses here. |
| Explore B · Anxiety | Heatmap cells count repeated pairs. The alternate point view shows locations of individual score pairs. | Full sample ρ = 0.65. The demo selection gives ρ = 0.47. | **University year** and **Gender** change the records. Compare count legends when the scale changes. |
| Explore C · Sleepiness | The bands are ordered by PHQ-9. Vertical position shows Epworth points. | Compare the location and overlap of the boxes and note the smaller extreme groups. | Both filters apply. Swap between the boxplot and **Median and middle half** depending on the comparison. |
| Explore D · Reported care | Positions on a common 0–100% scale show rates. Circles and squares distinguish the outcomes. | Read the percentages with their yes counts and valid denominators. | Both filters apply. The outcome dropdown shows diagnosis, treatment, or both. |
| Infographic · Epworth median and middle half | Each row is a PHQ-9 band. The horizontal dot position is the median and the line joins the quartiles. | Compare the five medians and look at where the quartile intervals overlap. | The printed group sizes and sample context let the figure stand on its own. |

**Boxplot details.** The median is the 50th percentile. The 25th and 75th percentiles bound the middle half of scores. The IQR is the width of that span. The boxplot's whiskers reach the furthest observations within 1.5 IQRs of the box. Isolated points beyond the whiskers are observations farther from the center. The lines in the infographic show spread among students. A confidence interval would instead express uncertainty about an estimate.

### Numbers to keep handy

Rates below are calculated from the cleaned CSV. The dashboard rounds its care percentages to whole numbers.

| Group | Valid PHQ-9 scores | Median PHQ-9 | Middle half | Scored 10+ |
|---|---:|---:|---:|---:|
| Full sample | 783 | 6 | 4–9 | 194/783 (24.8%) |
| Year 1 | 275 | 7 | 4–10 | 79/275 (28.7%) |
| Year 2 | 192 | 7 | 5–10 | 52/192 (27.1%) |
| Year 3 | 140 | 5 | 3–9 | 25/140 (17.9%) |
| Year 4 | 176 | 6 | 4–9 | 38/176 (21.6%) |
| Female | 403 | 7 | 5–10 | 116/403 (28.8%) |
| Male | 380 | 6 | 3–8.25 | 78/380 (20.5%) |

| Depression score group (PHQ-9) | Students in group | Valid Epworth scores | Median Epworth score | Middle half | Diagnosis yes / valid | Treatment yes / valid |
|---|---:|---:|---:|---:|---:|---:|
| None (0) | 19 | 19 | 4 | 1–6.5 | 1/19 (5.3%) | 1/19 (5.3%) |
| Minimal (1–4) | 226 | 222 | 4 | 3–6 | 12/226 (5.3%) | 10/225 (4.4%) |
| Mild (5–9) | 344 | 341 | 6 | 4–9 | 17/343 (5.0%) | 17/341 (5.0%) |
| Moderate (10–14) | 140 | 138 | 8 | 5–10 | 22/140 (15.7%) | 17/140 (12.1%) |
| Severe (15+) | 54 | 53 | 10 | 7–13 | 14/54 (25.9%) | 12/54 (22.2%) |

| Anxiety and depression score pairs | Female ρ (n) | Male ρ (n) |
|---|---:|---:|
| All university years | 0.65 (403) | 0.62 (380) |
| Year 1 | 0.65 (144) | 0.62 (131) |
| Year 2 | 0.61 (91) | 0.47 (101) |
| Year 3 | 0.63 (72) | 0.71 (68) |
| Year 4 | 0.69 (96) | 0.65 (80) |

Use the subgroup table to answer audience questions. The presentation focuses on one subgroup example so the audience can follow the interaction.

## Questions you may get

**Why normalize care responses by group size?** A raw count answers how many respondents reported a diagnosis or treatment. A percentage answers what share reported it among people with a valid response in the relevant group. For example, 22 reports in the 10–14 band is more than 14 reports in the Severe (15+) band, while the rates are about 16% and 26% because the first group is larger.

**Did about one quarter of the students have depression?** State the measurement precisely. About one quarter scored 10 or higher on a depression symptom questionnaire. In the separate diagnosis field, 66 of 782 valid responses reported a diagnosis. These numbers measure different things and cannot be used on their own to estimate how many students needed care.

**Does 0.65 mean that 65% of students had both anxiety and depression?** Spearman’s rho ranges from −1 to +1 and describes how consistently the ranks of two measures move together. The value 0.65 represents a positive association across score pairs. If asked for the count above both numeric thresholds, 115 students scored at least 10 on both questionnaires. That is a separate descriptive calculation from the same data.

**Why Spearman for this comparison?** The scores are bounded, discrete totals with many ties. Spearman measures rank association, which answers whether students with higher scores on one measure tend to have higher scores on the other, without requiring a straight-line relationship between the totals. The heatmap shows where the pairs actually fall.

**Why split 0 from 1–4 and use Severe (15+)?** Separating zero brings out a group with no symptom points on that scale. The project label Severe (15+) combines PHQ-9 scores of 15–19 (moderately severe) and 20–27 (severe) into one group. This makes the group larger than either standard band on its own. Standard PHQ-9 scoring groups 0–4 together. The GAD-7 group labeled Severe (15+) covers scores of 15–21 on the anxiety questionnaire. [PHQ-9 validation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC1495268/) · [GAD-7 validation study](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/410326)

**What happens if we separate the top two bands?** In this cleaned sample, the median Epworth score is 9 for PHQ-9 scores 15–19 (42 valid scores) and 11 for scores 20–27 (11 valid scores). That smaller group offers less information, so use the displayed Severe (15+) summary for the main takeaway. Keep this split in reserve for Q&A.

**Do these results show that depression causes sleepiness?** The study compares recorded scores from one sample. The records do not establish whether sleepiness or depression symptoms came first, or account for other factors that could affect both. Describe a relationship in the observed responses.

**Do symptoms improve as students progress through university?** Year 3 has a lower median than Year 1 in these records. Since the chart compares different year groups, a trajectory for individual students would require repeated observations.

**Can we generalize the gender difference?** The recorded groups differed in this sample. About 28.8% of female students and 20.5% of male students scored 10 or higher. Sample composition and related factors could influence that contrast. The visualization does not estimate a population gender difference.

**Can diagnosis and treatment percentages be compared directly?** You can compare the shares as two descriptions of the band. They use separate yes/no responses, and their denominators can differ. The two measures can include the same people. Subtracting the two percentages does not identify who received or needed care.

**Why do you use 773 for the infographic and 783 in the overview?** All 783 students had PHQ-9 and GAD-7 scores. Ten lack a valid Epworth score, so the sleepiness analysis uses 773 records. Reported diagnosis has 782 valid responses and treatment has 779.

**Why does the 4-to-10 difference matter if the groups overlap?** The center and the spread answer different questions. The centers describe typical scores by band. The spread shows the variation among students inside each band, and the overlap limits what the group trend says about any individual. The infographic communicates both.

## Rehearsal checklist

- Run once with only the slides and once with the dashboard. Time the handoffs and aim to reach the infographic by about 10 minutes.
- Before presenting, open the dashboard, the PDF slides, and the standalone infographic. Reset any filters from practice.
- If time is short, use the two heatmaps on slide 5 for the complete demo and keep slides 6–8. The point-view toggle and secondary comparisons are optional.
- Lead with the findings. Keep the dataset description to the university sample, the measures needed to read each chart, and the limits that affect interpretation.
- Use **reported symptom scores** and **reported diagnosis or treatment** consistently. Say **six Epworth points higher** for the gap between the two extreme medians.

[Dataset source](https://www.kaggle.com/datasets/shahzadahmad0402/depression-and-anxiety-data)
