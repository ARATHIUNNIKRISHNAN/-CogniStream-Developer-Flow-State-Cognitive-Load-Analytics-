# CogniStream
## Developer Flow-State & Cognitive Load Analytics

### Project Description
This project analyzes developer activity, interruptions, and cognitive flow using Python and data analytics.

### Technologies
- Python
- Polars
- Apache Airflow
- ClickHouse
- FastAPI
- React
- Tailwind CSS
- Tremor

### Development Progress

#### Week 1 – Project Setup and Data Extraction
- Created Python scripts for GitHub, Slack, and IDE event extraction using mock data.
- Generated JSON files to store extracted events.
- Configured an Apache Airflow DAG with three extraction tasks.
- Set up a React dashboard using Tailwind CSS and Tremor.
- Uploaded project code and files to GitHub.

#### Week 2 – Data Exploration and Cleaning
- Explored the CogniStream dataset containing 1,515 records.
- Used Polars for data inspection and cleaning.
- Identified and removed 15 duplicate records.
- Handled negative duration values by converting them to null.
- Converted timestamp values into datetime format.
- Standardized source and event type labels.
- Identified and flagged 4 suspicious duration records.
- Exported and verified the cleaned dataset containing 1,500 records.
- Saved the updated Jupyter Notebook and cleaned CSV dataset to GitHub.

#### Database and Backend Development
- Installed and configured ClickHouse.
- Created the CogniStream database and events table.
- Loaded and verified 6 sample events in ClickHouse.
- Developed FastAPI endpoints to retrieve analytics and developer activity.
- Configured CORS for frontend-backend communication.

#### Frontend Development
- Built a React dashboard using Tremor components.
- Added GitHub, Slack, and IDE event metric cards.
- Added total events and event distribution charts.
- Added developer activity and developer comparison sections.
- Connected the React dashboard to FastAPI endpoints.

### Remaining Tasks
- Develop uninterrupted Flow-State detection logic using Python and Polars.
- Identify context-switching events and interruption triggers.
- Calculate flow-state duration and context-switching metrics.
- Build Context-Switching visualizations in the React dashboard.
- Integrate and validate the complete analytics pipeline.
- Refine and polish the final dashboard.
