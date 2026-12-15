<div align="center">

# Data Preprocessing Project

**Comparative Analysis and Critical Evaluation of the OULAD Dataset, from raw learning records to early-risk prediction.**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

[About](#about) · [Content](#content) · [Early-risk prediction](#early-risk-prediction) · [Getting started](#getting-started) · [Team](#team)

</div>

## About

This repository hosts the assets of the **Data Preprocessing Project** assigned in the academic year 2025-2026 at the **Higher Institute of Digital Engineering** (Tunis University).

The project works on the Open University Learning Analytics Dataset (OULAD) and takes a comparative, critical look at how it can be prepared for analysis. It was later extended with an early-risk prediction experiment built on top of the preprocessing results.

### Highlights

- **Preprocessing techniques compared:** the different approaches are implemented side by side in notebooks.
- **A clean master dataset:** the preprocessing work produces a single, ready-to-use enrollment table.
- **Early-risk prediction:** features from the first four weeks are compared with a profile-only baseline.
- **Reusable utilities:** helper functions shared across the notebooks.

## Content

| Directory | What it holds |
| --- | --- |
| `code/` | Utility functions used for the project |
| `data/` | The data we worked on, including the dataset |
| `notebooks/` | All notebooks with the Python code for the different preprocessing techniques |

<details>
<summary><b>Project structure</b></summary>

```text
.
├── code/
│   └── util.py                                       # Shared helper functions
├── data/
│   ├── assessments.csv
│   ├── courses.csv
│   ├── studentAssessment.csv
│   ├── studentInfo.csv
│   ├── studentRegistration.csv
│   ├── studentVle_subfiles/                          # studentVle split into 11 parts
│   ├── vle.csv
│   └── clean_master_dataset.csv                      # Output of the preprocessing
├── notebooks/
│   ├── classical_preprocessing.ipynb                 # Classical preprocessing techniques
│   └── OULAD-early-risk-from-preprocessing.ipynb     # Early-risk prediction
└── README.md
```

</details>

## Early-risk prediction

The [main notebook](notebooks/OULAD-early-risk-from-preprocessing.ipynb) builds directly on last year's saved enrollment table. It recomputes activity and submission features using the **first four weeks** of a course and compares them with the **profile-only baseline**.

## Getting started

To run the notebooks, download the [original UCI OULAD archive](https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset) and save it as `data/oulad-data.zip`.

## Team

Built by the students of the Data Preprocessing course:

**[Skander Sfar Gandoura](https://github.com/JavaSkan)** · **Melik Bibi** · **Aymen Abdelmoumen** · **Mohammed Aziz Ayouni** · **Sara Hamdaoui**

### Project supervisor

**Alya Slimen**

## Dataset credits

Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2015). *Open University Learning Analytics dataset*. UCI Machine Learning Repository. [doi.org/10.24432/C5KK69](https://doi.org/10.24432/C5KK69), licensed under CC BY 4.0.
