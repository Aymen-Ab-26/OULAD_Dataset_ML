# OULAD join diagram and feature dictionary

The unit of analysis is one enrollment. The enrollment key is (`id_student`, `code_module`, `code_presentation`). The cutoff is the end of day 27, with day 0 as the start of the presentation.

```mermaid
flowchart TD
    I["studentInfo.csv<br/>One row per enrollment"]
    R["studentRegistration.csv<br/>One row per enrollment"]
    C["courses.csv<br/>One row per module and presentation"]
    E["Eligible roster<br/>One row per active enrollment on day 27"]
    L["studentVle.csv<br/>Student, resource and day activity"]
    S["studentAssessment.csv<br/>Student and assessment submissions"]
    A["assessments.csv<br/>One row per assessment"]
    V["Activity totals<br/>One row per enrollment"]
    B["Submission counts<br/>One row per enrollment"]
    T["Classification table<br/>One row per eligible enrollment"]

    I --> E
    R -->|"Left join on enrollment key"| E
    C -->|"Left join on module and presentation"| E
    E -->|"Keep eligible enrollment keys"| V
    L -->|"Filter days 0–27 and positive clicks, then group by enrollment key"| V
    S -->|"Filter days 0–27 and exclude banked submissions"| B
    A -->|"Supply module and presentation via id_assessment"| B
    E --> T
    V -->|"Left join on enrollment key"| T
    B -->|"Left join on enrollment key"| T
```

After the assessment-ID join, count distinct assessment IDs by enrollment. After both feature joins, fill missing aggregate counts with zero. The eligibility filter uses `date_registration <= 27`, a missing or later `date_unregistration`, and `module_presentation_length > 27`. A missing registration date leaves active status unconfirmed.

## Feature dictionary

The profile-only model uses the first nine features. The enriched model adds the last four. Profile availability assumes the historical profile fields reflect information recorded at enrollment. The source has no per-field update timestamps.

| Feature | Source | Calculation | Available |
| --- | --- | --- | --- |
| `code_module` | `studentInfo.csv` | Module code, one-hot encoded | At enrollment |
| `gender` | `studentInfo.csv` | Recorded gender category, one-hot encoded | At enrollment |
| `region` | `studentInfo.csv` | Recorded region, one-hot encoded | At enrollment |
| `highest_education` | `studentInfo.csv` | Highest recorded education level, one-hot encoded | At enrollment |
| `imd_band` | `studentInfo.csv` | Recorded deprivation band, one-hot encoded with an explicit Unknown category for missing values | At enrollment when recorded |
| `age_band` | `studentInfo.csv` | Recorded age band, one-hot encoded | At enrollment |
| `disability` | `studentInfo.csv` | Recorded disability indicator, one-hot encoded | At enrollment |
| `num_of_prev_attempts` | `studentInfo.csv` | Number of previous attempts at the module | At enrollment |
| `studied_credits` | `studentInfo.csv` | Recorded credits being studied | At enrollment |
| `total_clicks` | `studentVle.csv` | Sum positive `sum_click` values in days 0–27 | By the end of day 27 |
| `active_days` | `studentVle.csv` | Count distinct dates with positive clicks in days 0–27 | By the end of day 27 |
| `resources_accessed` | `studentVle.csv` | Count distinct `id_site` values with positive clicks in days 0–27 | By the end of day 27 |
| `submissions` | `studentAssessment.csv`, `assessments.csv` | Count distinct non-banked `id_assessment` values submitted in days 0–27 for the same module presentation | By the end of day 27 |

The pipeline applies median imputation and scaling to numeric columns and one-hot encoding to categorical columns. It fits these transformations using the training portion of each fold.

The target `at_risk` is derived from the eventual `studentInfo.final_result`. Fail and Withdrawn map to 1. Pass and Distinction map to 0. The four source labels are retained for error analysis. `id_student` groups splits, `code_presentation` links records, and the dates governing eligibility stay outside the model. Assessment scores are omitted because the files give submission dates without grade release dates.
