# CodeGuard AI – ApacheJIT Feature Dictionary

## 1. Dataset Information

**Dataset Name:** ApacheJIT  
**Dataset Paper:** ApacheJIT: A Large Dataset for Just-In-Time Defect Prediction  
**Total Records:** 106,674 commits  
**Total Columns:** 18  
**Target Variable:** `buggy`

ApacheJIT contains historical software commit information from Apache projects. The objective of CodeGuard AI is to predict whether a software commit is defect-inducing.


## 2. Dataset Files

| File | Records | Purpose |
|---|---:|---|
| apachejit_total.csv | 106,674 | Complete dataset |
| apachejit_train.csv | 44,834 | Training dataset |
| apachejit_test_large.csv | 30,111 | Main testing dataset |
| apachejit_test_small.csv | 7,526 | Smaller testing dataset |

### Dataset Split

- Training period: 2003–2016
- Testing period: 2017–2019
- Training data is approximately balanced.
- Testing data retains its original class imbalance.
- No overlapping commit IDs were found between training and test datasets.
- Every commit in the train and test files exists in the total dataset.

## 3. Column Information

The dataset contains 18 columns.

| Column | Data Type | Known Description | Initial Role |
|---|---|---|---|
| commit_id | String | Unique commit identifier | Identifier |
| project | String | Apache project name | Metadata |
| buggy | Boolean | Indicates whether the commit introduced a bug | Target |
| fix | Boolean | Fix-related indicator; exact meaning needs verification | Review / Exclude initially |
| year | Integer | Commit year | Candidate feature |
| author_date | Integer | Commit author timestamp | Candidate feature |
| la | Integer | Lines added | Candidate feature |
| ld | Integer | Lines deleted | Candidate feature |
| nf | Integer | Number of files changed | Candidate feature |
| nd | Integer | Number of directories changed | Candidate feature |
| ns | Integer | Number of subsystems changed | Candidate feature |
| ent | Float | Change entropy | Candidate feature |
| ndev | Float | Developer-related metric | Candidate feature |
| age | Float | Code age metric | Candidate feature |
| nuc | Float | Unique-change-related metric | Candidate feature |
| aexp | Integer | Author experience metric | Candidate feature |
| arexp | Float | Recent author experience metric | Candidate feature |
| asexp | Float | Subsystem author experience metric | Candidate feature |

**Note:** The descriptions above are preliminary interpretations. Exact feature definitions must be checked against the original ApacheJIT paper or its documentation before finalizing the feature engineering pipeline.

## 4. Initial Feature Selection Plan

### A. Target Variable

`buggy`

- This is the variable the machine learning model must predict.
- It must not be included among the input features.

### B. Identifier

`commit_id`

- Identifies individual commits.
- Should not be used as a normal numerical or categorical model feature.

### C. Metadata

`project`

- Identifies the Apache project associated with a commit.
- Its use as a model feature needs a deliberate decision and evaluation.

### D. Columns Requiring Further Investigation

`fix`

- Its exact meaning has not yet been verified.
- Exclude it from initial model inputs until its semantics and possible leakage risks are understood.

`year`, `author_date`

- Represent time information.
- Check their relationship and decide whether to retain, transform, or exclude them.
- Ensure that no information unavailable at prediction time is used.

### E. Candidate Input Features

The following columns are candidates for the initial model:

- la
- ld
- nf
- nd
- ns
- ent
- ndev
- age
- nuc
- aexp
- arexp
- asexp

These are not yet the final approved features. Their definitions and availability at prediction time must be verified.

## 5. Data Quality and Validation Results

The initial inspection and split validation produced these results:

- Total dataset: 106,674 rows and 18 columns.
- Missing values: None found in the inspected CSV files.
- Duplicate rows in total dataset: 0.
- Duplicate commit IDs in total dataset: 0.
- Train/test commit overlap: 0.
- Test Small is fully contained in Test Large.
- All train and test commit IDs exist in Total.

### Target Distribution

| Dataset | Buggy | Non-buggy |
|---|---:|---:|
| Total | 26.47% | 73.53% |
| Train | 50.01% | 49.99% |
| Test Large | 19.32% | 80.68% |
| Test Small | 19.24% | 80.76% |

## 6. Instructions for the Machine Learning Team

1. Use `apachejit_train.csv` for model training.
2. Use `apachejit_test_large.csv` for the main final evaluation.
3. Do not rebalance or alter the original test distribution.
4. Use `buggy` as the target variable.
5. Exclude `commit_id` and `buggy` from input features.
6. Exclude `fix` initially until its exact meaning is verified.
7. Investigate possible leakage and feature availability before training.
8. Evaluate using Precision, Recall, F1-score, PR-AUC and ROC-AUC, not accuracy alone.
9. Consider Logistic Regression, Random Forest and XGBoost.
10. Use SHAP for model explainability.

## 7. Current Status

**Completed:**
- ApacheJIT dataset downloaded.
- Four CSV files extracted and copied.
- Initial dataset inspection completed.
- Missing-value and duplicate checks completed.
- Train/test split validation completed.

**Pending:**
- Verify exact feature definitions from the original research paper.
- Finalize feature selection.
- Prepare approved model-ready data.
- Complete feature documentation.
