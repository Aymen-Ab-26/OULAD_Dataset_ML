# Data Preprocessing Project: Comparative Analysis and Critical Evaluation OULAD Dataset
This repository is hosting the different assets of the Assigned Data Preprocessing Project in the year 2025-2026 at the Higher Institute of Digital Engineering (Tunis Univerisity).

# Content
This repository contains mainly:
* `code` directory: some utility functions used for the project.
* `data` directory: the data that we worked on (including the dataset).
* `notebooks` directory: contains all notebooks for the python code used for the different preprocessing techniques.
* `outputs` directory: contains all outputs of the preprocessing techniques, especially data profiles and figures of the data profiling steps.
 
## Early-risk prediction

The [main notebook](notebooks/OULAD-early-risk-from-preprocessing.ipynb) builds directly on last year's saved enrollment table. It recomputes activity and submission features using the first four weeks and compares them with the profile-only baseline. The [raw CSV notebook](notebooks/OULAD-early-risk.ipynb) reproduces the same experiment from the original tables.

- [Four-page report](docs/early-risk/OULAD-report.pdf)
- [Join diagram and feature dictionary](docs/early-risk/OULAD-joins-and-features.md)
- [Held-out metrics](outputs/early-risk/test_metrics.csv) and [precision–recall curves](outputs/early-risk/precision-recall.png)

To run the notebooks, download the [original UCI OULAD archive](https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset) and save it as `data/oulad-data.zip`. Run all notebook cells with pandas, NumPy, scikit-learn, and Matplotlib installed.

## Team Members
* Skander Sfar Gandoura
* Melik Bibi
* Aymen Abdelmoumen
* Mohammed Aziz Ayouni
* Seif Chouk
* Adem Sahli

## Project Supervisor
* Alya Slimen
