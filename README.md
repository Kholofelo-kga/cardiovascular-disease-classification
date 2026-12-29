# Benchmarking myocardial infarction and coronary artery disease classification

Code and results for PLOS ONE manuscript PONE-D-26-47798: *Benchmarking myocardial infarction and coronary artery disease classification: ensemble learning, class balancing and model interpretation*.

The analysis compares four ensembles (Random Forest, Extra Trees, XGBoost, CatBoost) with logistic regression and a shallow decision tree, under no balancing, class weighting and SMOTENC. The two datasets are separate benchmark tasks. Neither validates the other, and the results do not support clinical use.

## Data

Raw data are available from the original sources:

- HDC: Maghdid and Rashid, Mendeley Data, version 2. https://doi.org/10.17632/65gxgy2nmg.2
- Cleveland: UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/45/heart+disease

## Method

- 5 x 5 repeated stratified nested cross-validation (25 outer folds) with a 5-fold inner grid search on ROC-AUC
- Pipeline order: imputation, scaling, class balancing, one-hot encoding, classifier; fitted on training partitions only
- Corrected resampled t-tests with Holm adjustment
- Calibration, predictor ablation and SHAP (PermutationExplainer)
- Base random seed: 42

## Software

Python 3.13, NumPy 2.4.6, pandas 2.2.3, SciPy 1.16.3, scikit-learn 1.6.1, imbalanced-learn 0.14.2, XGBoost 3.4.1, CatBoost 1.2.10, SHAP 0.54.1

## Contents

- Analysis notebook
- `results/`: cross-validation partitions, out-of-fold predictions, selected hyperparameters, statistical results, calibration, ablation, SHAP summaries and audit reports

Files from the originally submitted analysis (single 80/20 split, Gradient Boosting) are superseded. They remain available in the commit history.
