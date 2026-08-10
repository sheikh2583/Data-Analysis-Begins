# ============================================
# IMPORT LIBRARIES
# ============================================

import pandas as pd
from IPython.display import display, Markdown

# ============================================
# LOAD CLEANED DATASET
# ============================================

df = pd.read_csv("cleaned_dataset.csv")

display(Markdown("# Hybrid Encoding of Categorical Data"))

# ============================================
# ORDINAL ENCODING MAPS
# ============================================

encoding_maps = {

    # ========================================
    # TARGET VARIABLE (GPA)
    # ========================================

    "Which GPA range best describes your current CGPA?": {
        "Below 2.50": 0,
        "2.50 – 2.99": 1,
        "3.00 – 3.49": 2,
        "3.50 – 4.00": 3
    },

    # ========================================
    # EXAM PREPARATION
    # ========================================

    "When do you usually begin preparing seriously for exams?": {
        "Night before": 0,
        "2–3 days before": 1,
        "About 1 week before": 2,
        "2+ weeks before": 3,
        "Throughout the semester": 4
    },

    # ========================================
    # ATTENDANCE
    # ========================================

    "How often do you attend classes?": {
        "Less than 30%": 0,
        "30–50%": 1,
        "50–70%": 2,
        "70–90%": 3,
        "More than 90%": 4
    },

    # ========================================
    # REVISION HABIT
    # ========================================

    "How often do you revise lecture materials after class?": {
        "Never": 0,
        "Only before exams": 1,
        "Weekly": 2,
        "Multiple times weekly": 3,
        "Almost daily": 4
    },

    # ========================================
    # DISTRACTION
    # ========================================

    "During study sessions, how often do you get distracted by your phone/social media?": {
        "Rarely": 0,
        "Sometimes": 1,
        "Frequently": 2,
        "Almost constantly": 3
    },

    # ========================================
    # LECTURE CONFIDENCE
    # ========================================

    "How confident are you in your understanding after attending lectures?": {
        "Very low": 0,
        "Low": 1,
        "Moderate": 2,
        "High": 3,
        "Very high": 4
    },

    # ========================================
    # SLEEP SCHEDULE
    # ========================================

    "How would you describe your sleep schedule during the semester?": {
        "Completely irregular": 0,
        "Mostly irregular": 1,
        "Somewhat regular": 2,
        "Very regular": 3
    },

    # ========================================
    # GAMING
    # ========================================

    "How often do you play video games during the semester?": {
        "Never": 0,
        "Occasionally": 1,
        "Several times a week": 2,
        "Daily": 3,
        "Multiple hours daily": 4
    },

    # ========================================
    # MOVIES / ANIME
    # ========================================

    "How often do you watch movies/series/anime during academic weeks?": {
        "Rarely": 0,
        "1–2 times weekly": 1,
        "Several times weekly": 2,
        "Daily": 3
    },

    # ========================================
    # AWAKE PAST 2AM
    # ========================================

    "How often do you stay awake past 2 AM?": {
        "Rarely": 0,
        "Sometimes": 1,
        "Frequently": 2,
        "Almost every day": 3
    },

    # ========================================
    # PROCRASTINATION
    # ========================================

    "How would you rate your procrastination level?": {
        "Very low": 0,
        "Low": 1,
        "Moderate": 2,
        "High": 3,
        "Extreme": 4
    },

    # ========================================
    # STRESS
    # ========================================

    "How stressed do you usually feel before exams?": {
        "Very low": 0,
        "Moderate": 1,
        "High": 2,
        "Extreme": 3
    },

    # ========================================
    # MOTIVATION
    # ========================================

    "How motivated do you generally feel toward academic work?": {
        "Very low": 0,
        "Low": 1,
        "Moderate": 2,
        "High": 3,
        "Very high": 4
    },

    # ========================================
    # DEADLINES
    # ========================================

    "How often do you miss deadlines or submit late?": {
        "Never": 0,
        "Rarely": 1,
        "Sometimes": 2,
        "Frequently": 3
    },

    # ========================================
    # DISCIPLINE
    # ========================================

    "How would you rate your overall academic discipline?": {
        "Very poor": 0,
        "Poor": 1,
        "Average": 2,
        "Good": 3,
        "Excellent": 4
    },

    # ========================================
    # FOCUS
    # ========================================

    "How easily can you maintain focus while studying?": {
        "Very difficult": 0,
        "Difficult": 1,
        "Moderate": 2,
        "Easy": 3,
        "Very easy": 4
    }
}

# ============================================
# APPLY ORDINAL ENCODING
# ============================================

for column, mapping in encoding_maps.items():

    df[column] = df[column].map(mapping)

# ============================================
# ONE-HOT ENCODING COLUMNS
# ============================================

one_hot_columns = [

    "When do you usually start assignments/projects?",

    "How often do you study with friends/group study?",

    "How noisy is your usual study environment?",

    "When facing difficult academic topics, what do you usually do?"
]

# ============================================
# APPLY ONE-HOT ENCODING
# ============================================

df = pd.get_dummies(
    df,
    columns=one_hot_columns,
    dtype=int
)

# ============================================
# VERIFY ENCODING
# ============================================

display(Markdown("## Hybrid Encoded Dataset Preview"))

display(df.head())

# ============================================
# CHECK DATA TYPES
# ============================================

display(Markdown("## Data Types After Encoding"))

dtypes_df = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.values
})

display(dtypes_df)

# ============================================
# CHECK FOR FAILED ENCODING
# ============================================

display(Markdown("## Missing Values After Encoding"))

missing_df = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

display(missing_df)

# ============================================
# DATASET SHAPE
# ============================================

display(Markdown("## Final Dataset Shape"))

shape_df = pd.DataFrame({
    "Rows": [df.shape[0]],
    "Columns": [df.shape[1]]
})

display(shape_df)

# ============================================
# SAVE ENCODED DATASET
# ============================================

df.to_csv(
    "encoded_dataset.csv",
    index=False
)

# ============================================
# COMPLETE
# ============================================

display(Markdown(
    "## ✅ Hybrid Encoding Complete"
))