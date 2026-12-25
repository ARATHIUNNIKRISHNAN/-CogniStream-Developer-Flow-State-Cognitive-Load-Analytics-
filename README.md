CogniStream

Developer Flow-State & Cognitive Load Analytics

Project Description

This project analyzes developer activity, interruptions, and cognitive flow using Python and data analytics.

Technologies

- Python
- Polars
- Apache Airflow
- React
- Tailwind CSS
- Tremor

Development Progress

Week 1 – Project Setup and Data Extraction

- Created Python scripts for GitHub, Slack, and IDE event extraction using mock data.
- Generated JSON files to store the extracted events.
- Configured an Apache Airflow DAG with three extraction tasks.
- Set up a React dashboard using Tailwind CSS and Tremor.
- Uploaded project code and files to GitHub.

Week 2 – Data Exploration and Cleaning

- Explored the CogniStream dataset containing 1,515 records.
- Used Polars for data inspection and cleaning.
- Identified and removed 15 duplicate records.
- Handled negative duration values by converting them to null.
- Converted timestamp values into datetime format.
- Standardized source and event type labels.
- Identified and flagged 4 suspicious duration records.
- Exported and verified the cleaned dataset containing 1,500 records.
- Saved the updated Jupyter Notebook and cleaned CSV dataset to GitHub.

Remaining Week 2 Tasks

- Set up the ClickHouse database.
- Process extracted JSON payloads using Polars.
- Load processed data into ClickHouse.
- Connect the dashboard with processed data.
- Develop analytics and visualizations.
