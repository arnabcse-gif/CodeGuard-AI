# CodeGuard AI – Feature Dictionary

## 1. Dataset Information

- **Dataset:** ApacheJIT
- **Source:** ApacheJIT – A Large Dataset for Just-In-Time Defect Prediction
- **Dataset format:** CSV
- **Total records:** 106,674
- **Total columns:** 18
- **Target variable:** `buggy`

This document provides preliminary descriptions of the dataset columns. Some feature definitions still need verification against the original research paper and dataset documentation.

## 2. Column Descriptions

| Column | Preliminary description | Role |
|---|---|---|
| `commit_id` | Unique identifier of a commit | Identifier |
| `project` | Apache project associated with the commit | Metadata |
| `buggy` | Indicates whether the commit is defect-inducing (`True` or `False`) | Target variable |
| `fix` | Fix-related indicator; exact meaning requires verification | Exclude initially |
| `year` | Year associated with the commit | Time metadata |
| `author_date` | Commit author date represented as a numeric value | Time metadata |
| `la` | Lines added | Candidate feature |
| `ld` | Lines deleted | Candidate feature |
| `nf` | Number of files changed | Candidate feature |
| `nd` | Number of directories changed | Candidate feature |
| `ns` | Number of subsystems changed | Candidate feature |
| `ent` | Change entropy | Candidate feature |
| `ndev` | Developer-related metric | Candidate feature |
| `age` | Code age-related metric | Candidate feature |
| `nuc` | Unique-change-related metric | Candidate feature |
| `aexp` | Author experience-related metric | Candidate feature |
| `arexp` | Author recent experience-related metric | Candidate feature |
| `asexp` | Author subsystem experience-related metric | Candidate feature |

**Important:** Descriptions marked preliminary are not final scientific definitions. Verify their exact calculation and interpretation before using them in the final report.

## 3. Initial Machine Learning Feature Selection

### Candidate input features

The following 12 columns are proposed for initial investigation:

- `la`
- `ld`
- `nf`
- `nd`
- `ns`
- `ent`
- `ndev`
- `age`
- `nuc`
- `aexp`
- `arexp`
- `asexp`

These are candidate features, not yet a finalized model input list.

### Target variable

- `buggy`

The model will attempt to predict whether a commit is defect-inducing.

### Columns excluded from initial model inputs

| Column | Reason |
|---|---|
| `commit_id` | Identifier, not a predictive feature |
| `buggy` | Target variable; must not be included as an input |
| `fix` | Exclude until its meaning and prediction-time availability are verified |
| `project` | Keep as metadata initially; investigate before deciding whether to use |
| `year` | Time metadata; evaluate whether it is appropriate for prediction |
| `author_date` | Time metadata; evaluate whether it is appropriate for prediction |

## 4. Dataset Split Information

| Dataset file | Records | Period | Buggy percentage |
|---|---:|---|---:|
| `apachejit_train.csv` | 44,834 | 2003–2016 | 50.01% |
| `apachejit_test_large.csv` | 30,111 | 2017–2019 | 19.32% |
| `apachejit_test_small.csv` | 7,526 | 2017–2019 | 19.24% |
| `apachejit_total.csv` | 106,674 | 2003–2019 | 26.47% |

The training set is balanced, while the test sets retain an imbalanced class distribution. The large test set represents later commits and is intended for realistic future-period evaluation.

## 5. Important Data Science Notes

1. Do not include `buggy` among model input features.
2. Do not use `commit_id` as a normal numeric or categorical model feature.
3. Investigate the meaning of `fix` before considering it.
4. Check whether every selected feature is available at the time a prediction would be made.
5. Avoid target leakage.
6. Preserve the original test-set class distribution.
7. Evaluate using precision, recall, F1-score, PR-AUC and ROC-AUC, not accuracy alone.
8. Consider chronological evaluation because the training and test sets cover different time periods.
9. Verify feature definitions against the original ApacheJIT research documentation before finalizing the methodology.

## 6. Current Status

**Status: Preliminary – Under verification**

The column names, record counts, and dataset split statistics have been inspected. Exact feature definitions, feature availability, and final model inputs still require verification.

