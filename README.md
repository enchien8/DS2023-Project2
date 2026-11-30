# Student Depression Analytics

Ethan Chien, Will Choi, Rachel Yi, Diana Wang, and Maggie Lin

Higher PHQ-9 symptom score bands went with higher median daytime sleepiness in this sample of University of Lahore undergraduates. The dashboard lets viewers compare the underlying distributions, explore whether patterns persist within selected groups, and compare reported diagnosis and treatment.

| Submission item | File |
|---|---|
| Voilà dashboard | [Dashboard.ipynb](Dashboard.ipynb) |
| Presentation slides | [Presentation.pdf](Presentation.pdf) · [Python source](Presentation.py) |
| Draft infographic | [Infographic-draft.pdf](Infographic-draft.pdf) · [Python source](Infographic.py) |
| Graph explanations and a timed walkthrough | [Presenter guide](Presenter-guide.md) |
| Evidence, reusable figures, and authoring notes | [Presentation reference notebook](Project2-Presentation-Reference.ipynb) |

## Questionnaire names

| Questionnaire | Score label | Range |
|---|---|---:|
| Patient Health Questionnaire (PHQ-9) | Depression symptom score (PHQ-9) | 0–27 |
| Generalized Anxiety Disorder scale (GAD-7) | Anxiety symptom score (GAD-7) | 0–21 |
| Epworth Sleepiness Scale (Epworth) | Daytime sleepiness score (Epworth) | 0–24 |

Named score groups use **None (0)**, **Minimal (1–4)**, **Mild (5–9)**, **Moderate (10–14)**, and **Severe (15+)**. For PHQ-9, the project combines scores of 15–19 and 20–27 into the top group. For GAD-7, the top group covers scores of 15–21. Figure 7 in the presentation reference notebook shows score ranges alone.

## Run locally

In VS Code or Jupyter, open **Dashboard.ipynb** from the repository folder, select the project Python environment, and choose **Run All**.

For the standalone browser view, create the project environment once with `python3 -m venv .venv`. Then run these commands from the repository directory:

```sh
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m voila Dashboard.ipynb
```

Using the project interpreter keeps Voilà and its Python kernel in the same environment. If port 8866 is already in use, stop the earlier server with **Ctrl+C** or launch with `--port=8867`.

The dashboard opens on **Overview**, with the study context and static charts. Select **Explore data** or **Explore** in the navigation to use one interactive chart at a time. In **Student groups**, use **Compare by** to switch between university years and gender. In **Anxiety**, choose a density heatmap, individual points, or PHQ-9 by GAD-7 group. To regenerate the PDFs from the cleaned data, run `python Infographic.py` and `python Presentation.py`.

## Binder deployment

Binder requires a publicly readable GitHub repository. Publish the dashboard notebook, requirements, and cleaned data needed by the notebook to an approved public repository. On Binder, use the URL path `voila/render/Dashboard.ipynb`. Confirm that the page loads and the controls respond before submitting the address. [Official Binder instructions](https://mybinder.readthedocs.io/en/latest/examples/sample_repos.html#interactive-dashboard-from-notebook-with-voila)

## Source

The notebook uses the supplied cleaned version of [Depression and Anxiety Data](https://www.kaggle.com/datasets/shahzadahmad0402/depression-and-anxiety-data). One row represents one student. The CSV preserves its supplied column names and severity values. The analysis derives the display groups from questionnaire totals.
