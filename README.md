# Student Academic Performance Prediction Using Machine Learning

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Latest-orange.svg)](https://scikit-learn.org/)
[![Data Science](https://img.shields.io/badge/Data%20Science-Pipeline-green.svg)]()

## 📝 Overview
This project investigates the direct relationship between student lifestyle habits, daily study behavior, and final academic outcomes using Machine Learning classification models. 

By analyzing a custom survey dataset mapping behavioral and academic attributes, this project explores model performance across **three distinct GPA granularity schemes** to determine how predictably lifestyle impacts academic success.

---

## 🎯 Objectives
* **Data Synthesis & Collection:** Create and curate a realistic student behavior dataset via real surveys and controlled synthetic augmentation.
* **Pipeline Engineering:** Preprocess, handle missing data, and apply targeted encoding strategies (Ordinal and One-Hot) to behavioral data.
* **Granularity Analysis:** Compare how label granularity (4-class vs. 3-class vs. Binary) affects predictive accuracy.
* **Feature Attribution:** Isolate and identify the most influential behavioral factors that drive higher academic performance.

---

## 📊 Dataset & Classification Schemes

### Data Collection
To preserve student privacy, sensitive identifying information (names, emails) was excluded. Instead of exact decimal GPAs, the target variables were binned into ranges using three distinct classification paradigms to test model sensitivity:

| Classification Scheme | Target Classes | Ideal For |
| :--- | :--- | :--- |
| **1. Four-Class (Fine-Grained)** | • Below 2.50<br>• 2.50 – 2.99<br>• 3.00 – 3.49<br>• 3.50 – 4.00 | Granular academic tracking |
| **2. Three-Class (Tiers)** | • Below 3.00<br>• 3.00 – 3.49<br>• 3.50 – 4.00 | Identifying mid-tier vs. top-tier performers |
| **3. Binary (Coarse)** | • Low GPA<br>• High GPA | General risk/success screening |

### Core Survey Features Analyzed
The pipeline processes **19 distinct behavioral dimensions**, spanning:
* **Academic Discipline:** Exam preparation, class attendance, revision frequency, and deadline management.
* **Mental & Environment Drivers:** Procrastination level, focus ability, academic stress, motivation, and study noise levels.
* **Lifestyle & Distractions:** Sleep schedules, gaming frequency, social media distraction, and late-night activity.

---

## ⚙️ Data Preprocessing Pipeline
[Raw Survey Data] ➔ [Metadata Removal] ➔ [Null/Duplicate Checks] ➔ [Feature Encoding] ➔ [Train/Test Split]
1. **Cleaning:** Dropping administrative metadata, verifying row uniqueness, and evaluating missing entries.
2. **Ordinal Encoding:** Applied to structured categorical scales (e.g., *Low ➔ Medium ➔ High*).
3. **One-Hot Encoding:** Applied to nominal categorical features with no inherent sequence.
4. **Partitioning:** Splitting processed matrices into stratified training and testing sets to guarantee class distribution stability.

---

## 🤖 Machine Learning Framework

The dataset was evaluated across a diverse suite of classical machine learning algorithms:
* 🌲 **Random Forest Classifier** (Ensemble baseline)
* 📐 **Support Vector Machine (SVM)**
* 📉 **Logistic Regression**
* 🌿 **Decision Tree Classifier**
* 👥 **K-Nearest Neighbors (KNN)**

### Evaluation Metrics
Models were thoroughly vetted using **Accuracy, Precision, Recall, and F1-Score** (weighted averages), complemented by **Confusion Matrices** to trace misclassifications and **Feature Importance Plots** to map behavioral impact.

---

## 💡 Key Findings

> 📌 **Granularity vs. Accuracy**
> Binary classification achieved significantly higher accuracy than fine-grained (4-class) GPA prediction. Behavioral data is highly effective at mapping macro performance trends but struggles with micro-level boundary splits.

* **The "Grey" Zone:** Intermediate GPA categories showed heavy behavioral overlap, indicating that mid-tier students often share identical day-to-day habits with both high and low performers.
* **The Drivers of Success:** Features tied directly to **academic discipline, motivation, attendance, and focus ability** consistently held the highest predictive weight across all models.
* **The Limit of Lifestyle:** Lifestyle attributes alone (gaming, sleep schedules) are insufficient for predicting pinpoint GPA tiers without baseline historical academic data.

---

## 🛠️ Technologies Used
* **Languages:** Python
* **Data Libraries:** Pandas, NumPy
* **Machine Learning:** Scikit-learn
* **Visualization:** Matplotlib, Seaborn
* **Environment:** Jupyter Notebook

---

## 📁 Project Structure

```text
│   README.md
│   
├───Data
│       CleanedDataset.csv
│       EncodedDataset.csv
│       SurveyDataset.csv
│       
├───Docs
│       CSE 4622- Term Project Instructions.pdf
│       ML Survey.pdf
│       Project Template.zip
│
├───Models
│   ├───DecisionTree
│   ├───KNN
│   ├───LogisticRegression
│   ├───RandomForest
│   │       RandomForestBinary.ipynb
│   │       RandomForestFour.ipynb
│   │       RandomForestThree.ipynb
│   │
│   └───SVM
├───Results
│   ├───confusion_matrices
│   └───figures
└───Scripts
        cleaning.py
        encoding.py
        FormAugmentationScript.py

