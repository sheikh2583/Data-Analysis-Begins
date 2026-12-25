# Predicting student GPA from study habits

A machine-learning study of how lifestyle and study behaviour relate to academic results. We surveyed students, encoded their answers, and compared five classifiers on three versions of the same question: two, three or four GPA bands.

Term project for CSE 4622, Machine Learning Lab, Islamic University of Technology.

## Results

Accuracy on a stratified 20% test split of 99 responses:

| Model | 2 bands | 3 bands | 4 bands |
|---|---:|---:|---:|
| Random Forest | **81%** | 58% | **59%** |
| Support Vector Machine | 79% | **60%** | 52% |
| Decision Tree | 78% | 57% | 47% |
| K-Nearest Neighbours | 78% | 49% | 48% |
| Logistic Regression | 77% | 58% | 46% |
| *Always predict the largest band* | *62%* | *38%* | *35%* |

![Random Forest scores for the two-band task](Results/figures/RandomForest/RandomForestBinary/classification_report_metrics.png)

## What we found

- **Habits separate high from low GPA well.** All five models beat the majority baseline in every setting.
- **The middle is hard to tell apart.** In the three-band task, the 3.00–3.49 band had the lowest F1-score for every model.
- **Confidence, motivation, focus and discipline matter most.** They were the strongest Random Forest features in the three-band and four-band tasks.

## Method

1. **Collect:** a student survey, extended with controlled synthetic augmentation. Names and emails are excluded from the modelling data, and the survey files stay out of this repository.
2. **Clean:** remove metadata, duplicates and missing entries.
3. **Encode:** ordinal encoding for ordered answers and one-hot encoding for the rest.
4. **Train and compare:** the same stratified split for every model, scored with accuracy, precision, recall, F1 and confusion matrices.

## GPA bands

| Task | Bands |
|---|---|
| 2 bands | Low, High |
| 3 bands | Below 3.00, 3.00–3.49, 3.50–4.00 |
| 4 bands | Below 2.50, 2.50–2.99, 3.00–3.49, 3.50–4.00 |

## Layout

```text
Data/       notes on the survey data
Docs/       project brief and survey form
Models/     one folder per classifier, one notebook per task
Results/    confusion matrices and figures
Scripts/    cleaning, encoding and notebook utilities
```

Built with Python, pandas, scikit-learn, Matplotlib and Seaborn.

## Authors

[@sssatty](https://github.com/sssatty) and [@sheikh2583](https://github.com/sheikh2583). Forked from [sssatty/perf-classifier](https://github.com/sssatty/perf-classifier).
