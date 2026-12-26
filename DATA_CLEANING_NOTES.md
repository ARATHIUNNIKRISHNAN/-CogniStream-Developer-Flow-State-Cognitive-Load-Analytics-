# CogniStream – Data Cleaning Notes

## Dataset Overview
- Original dataset records: 1515
- Final cleaned records: 1500
- Data processing tool: Polars

## Data Cleaning Activities
- Identified and removed 15 duplicate records.
- Converted negative duration values into null values.
- Converted timestamp column into datetime format.
- Standardized source and event type labels.
- Analyzed missing values across dataset columns.
- Identified and flagged 4 suspicious duration records (999 minutes).

## Final Output
- Exported the cleaned dataset as `CogniStream_Cleaned_Dataset.csv`.
- Verified the exported dataset contains 1500 records and 13 columns.

## Learning Outcome
Gained practical experience in dataset inspection, data cleaning, duplicate handling, missing value analysis, and data export using Polars.
