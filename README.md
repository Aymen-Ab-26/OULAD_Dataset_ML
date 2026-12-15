<div align="center">

# Early Student Risk Prediction

**Can we spot students heading for failure or withdrawal early enough to help them? A machine learning mini-project on the OULAD dataset.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

[About](#about) · [The idea](#the-idea) · [Approach](#approach) · [Models](#models) · [Findings](#findings) · [Limitations](#limitations) · [Repository](#repository) · [Team](#team)

</div>

## About

Online courses generate a constant stream of data, but support only helps when it reaches students **early**. This project asks whether the first weeks of a course are enough to tell which students are likely to fail or withdraw, and how much **early behavior on the learning platform** adds to what we already know about a student at enrollment.

It is a Machine Learning mini-project at the **Higher Institute of Digital Engineering (HIDE), University of Tunis**, for the academic year 2026/2027, built on the Open University Learning Analytics Dataset (OULAD).

### Highlights

- **A realistic prediction point:** predictions are made at the end of the fourth week, early enough to leave time for support.
- **A fair comparison:** student profile alone versus profile plus early activity, on identical splits.
- **Leakage-aware evaluation:** no student ever appears in both the training and the test data.
- **Judged like a real support team:** models are scored on how well their most confident alerts hit students who truly need help.
- **Honest conclusions:** the report is open about what the model still misses.

## The idea

Every enrollment, meaning one student in one module presentation, is labeled **at risk** if it later ended in failure or withdrawal, and **not at risk** if it ended in a pass or distinction.

At the end of week four, the model sees only what was knowable by then and ranks students by how likely they are to be at risk. Students who had already withdrawn, or whose module had already ended, are left out, so the model is never asked about something that has already happened.

## Approach

The project builds one shared table with a row per enrollment, then compares two views of each student.

| Feature set | What it contains |
| --- | --- |
| **Profile only** | What is known at enrollment: module, gender, region, education, deprivation band, age band, previous attempts, credits, disability and how early the student registered |
| **Profile + early activity** | The profile, plus how much the student used the platform and how many assessments they submitted during the first weeks |

A few deliberate design choices:

- **No grades.** Submission dates do not tell us when a grade became available, so using grades could leak the future.
- **Zero activity is a signal.** Students with no recorded activity are far more likely to be at risk, so missing activity is kept as zero instead of being treated as missing data.
- **No identifiers or outcome labels** are ever used as inputs.
- **Encoding and scaling** are fitted on training data only, then applied to the test data.

Data preparation lives in `classical_preprocessing.ipynb`, and it is a means to an end here rather than the focus of the project.

## Models

Simple, interpretable models were compared first on both feature sets: **Logistic Regression**, **K-Nearest Neighbors** and a **decision tree**. Because early activity clearly helped, the richer feature set was then carried into ensemble methods: **Bagging**, **Random Forest** and **AdaBoost**.

Evaluation follows a strict protocol:

- A **group-aware train/test split** keeps each student entirely on one side.
- **Stratified group cross-validation** is used for model selection and tuning.
- Tuning optimizes **average precision**, which summarizes the whole precision-recall ranking.
- Final results are reported on held-out data with a fixed **alert budget**: the highest-scoring predictions are flagged, then **precision** (how many alerts were right) and **recall** (how many at-risk students were found) are measured.

## Findings

- **Early behavior matters.** Adding early platform activity and submissions improved every model compared with the profile alone.
- **Better alerts at no extra cost.** With the same number of alerts, the activity-aware model flagged noticeably more students who really did fail or withdraw, and far fewer who passed. Support teams get more accurate targeting without a bigger workload.
- **Gains come from both outcomes.** The extra correct alerts included both future failures and future withdrawals.
- **Ensembles edge ahead.** Random Forest performed best on held-out data, closely followed by Logistic Regression, KNN and AdaBoost, so a simple model captures most of the benefit.

## Limitations

- Even the best model **misses most at-risk students**, because a limited alert budget caps how many can be found.
- Clicks measure **recorded activity, not learning**.
- Profile fields are assumed to be **available at enrollment**.
- Testing on historical data does not prove performance on **future presentations**.
- The model should **support, not replace, human judgment**, and its behavior across student subgroups should be checked before any real-world use.

## Repository

| Path | What it holds |
| --- | --- |
| `notebooks/OULAD-early-risk-from-preprocessing.ipynb` | The early-risk experiment: features, models, validation and held-out results |
| `notebooks/classical_preprocessing.ipynb` | The preprocessing behind the shared enrollment table |
| `data/` | The OULAD tables and the clean master dataset |

To rerun the notebooks, download the [original UCI OULAD archive](https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset) and save it as `data/oulad-data.zip`.

## Team

Built by:

**Aymen Abdelmoumen** · **Melik Bibi** · **Mohamed Aziz Ayouni** · **Sarra Hamdaoui** · **[Skander Sfar Gandoura](https://github.com/JavaSkan)**

## Dataset credits

Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2015). *Open University Learning Analytics dataset*. UCI Machine Learning Repository. [doi.org/10.24432/C5KK69](https://doi.org/10.24432/C5KK69), licensed under CC BY 4.0.
