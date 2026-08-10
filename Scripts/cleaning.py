# ============================================
# IMPORT LIBRARIES
# ============================================

import pandas as pd
import numpy as np

from IPython.display import display, Markdown

# ============================================
# NOTEBOOK DISPLAY SETTINGS
# ============================================

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 10)
pd.set_option('display.max_colwidth', 100)

# ============================================
# LOAD DATASET
# ============================================

df = pd.read_csv("Dataset.csv")

# ============================================
# TITLE
# ============================================

display(Markdown("# Student Performance Dataset Analysis"))

# ============================================
# FIRST 5 ROWS
# ============================================

display(Markdown("## First 5 Rows"))

display(df.head())

# ============================================
# DATASET SHAPE
# ============================================

display(Markdown("## Dataset Shape"))

shape_df = pd.DataFrame({
    "Rows": [df.shape[0]],
    "Columns": [df.shape[1]]
})

display(shape_df)

# ============================================
# COLUMN NAMES
# ============================================

display(Markdown("## Column Names"))

columns_df = pd.DataFrame({
    "Columns": df.columns
})

display(columns_df)

# ============================================
# DATA TYPES
# ============================================

display(Markdown("## Data Types"))

dtypes_df = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.values
})

display(dtypes_df)

# ============================================
# REMOVE USELESS COLUMNS
# ============================================

df = df.drop(columns=[
    "Response ID",
    "Submitted At",
    "Email"
])

# ============================================
# AFTER CLEANING
# ============================================

display(Markdown("## Dataset After Cleaning"))

display(df.head())

# ============================================
# MISSING VALUES
# ============================================

display(Markdown("## Missing Values"))

missing_df = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

display(missing_df)

# ============================================
# DUPLICATES
# ============================================

duplicates = df.duplicated().sum()

display(Markdown("## Duplicate Rows"))

duplicates_df = pd.DataFrame({
    "Duplicate Rows": [duplicates]
})

display(duplicates_df)

# ============================================
# GPA DISTRIBUTION
# ============================================

display(Markdown("## GPA Distribution"))

gpa_distribution = df[
    "Which GPA range best describes your current CGPA?"
].value_counts().reset_index()

gpa_distribution.columns = [
    "GPA Range",
    "Count"
]

display(gpa_distribution)

# ============================================
# SUMMARY STATISTICS
# ============================================

display(Markdown("## Dataset Summary"))

summary_df = df.describe(include='all').transpose()

display(summary_df)

# ============================================
# SAVE CLEANED DATASET
# ============================================

df.to_csv(
    "cleaned_dataset.csv",
    index=False
)

# ============================================
# COMPLETION MESSAGE
# ============================================

display(Markdown(
    "## ✅ Data Cleaning Complete"
))