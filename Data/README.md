# Data

This folder holds the survey data used in this project:

- `SurveyDataset.csv` — raw survey export (includes respondent email addresses)
- `CleanedDataset.csv` — cleaned dataset (output of `Scripts/cleaning.py`)
- `EncodedDataset.csv` — encoded dataset used for modeling (output of `Scripts/encoding.py`)

These files are **excluded from version control** (see `.gitignore`) because
the raw export contains personally identifiable information (respondent
emails). To reproduce them locally, place the raw export at
`Data/SurveyDataset.csv` and run:

```bash
python Scripts/cleaning.py
python Scripts/encoding.py
```
