# CogniStream
## Developer Flow-State & Cognitive Load Analytics

### Project Overview
CogniStream is a developer activity analytics project designed to analyze coding events, interruptions, and potential cognitive flow patterns.

The project uses data engineering and analytics technologies to collect, clean, process, store, and visualize developer activity data.

### Problem Statement
Developer productivity can be affected by interruptions and frequent context switching. CogniStream explores developer activity patterns and potential interruption relationships to support better understanding of development workflows.

### Technologies Used
- Python
- Polars
- Apache Airflow
- ClickHouse
- FastAPI
- React
- Tailwind CSS
- Tremor
- Vite
- Git and GitHub

### Project Development Progress

#### Week 1 – Project Setup and Data Extraction
- Created Python scripts for GitHub, Slack, and IDE event extraction using mock data.
- Generated JSON files to store extracted events.
- Configured an Apache Airflow DAG with three extraction tasks.
- Set up a React dashboard using Tailwind CSS and Tremor.
- Uploaded project code and files to GitHub.

#### Week 2 – Data Exploration and Cleaning
- Explored the raw dataset containing 1,515 records.
- Used Polars for data inspection and cleaning.
- Identified and removed 15 duplicate records.
- Converted negative duration values to null.
- Converted timestamps into datetime format.
- Standardized source and event type labels.
- Identified and flagged 4 suspicious duration records.
- Exported and verified the cleaned dataset containing 1,500 records.

#### Week 2 – Database and Backend Development
- Installed and configured ClickHouse.
- Created the CogniStream database.
- Created the `events_new` table with nullable timestamp support.
- Loaded and verified 1,500 cleaned records.
- Developed FastAPI endpoints:
  - `/` – API health check.
  - `/analytics` – Event counts by source.
  - `/developer-activity` – Developer-wise event counts.
- Configured CORS for frontend-backend communication.
- Used environment variables for database configuration.

#### Week 2 – Frontend Development
- Developed a React dashboard using Tremor.
- Added GitHub, Slack, IDE, and Total Events metric cards.
- Added Event Distribution charts.
- Added Developer Activity Insights.
- Added Developer Comparison.
- Added Highest Activity and Project Status sections.
- Connected the dashboard to the FastAPI backend.

#### Week 3 – Flow-State and Interruption Analysis
- Analyzed coding events using Python and Polars.
- Examined developer sessions and coding event sequences.
- Calculated time gaps between coding events.
- Analyzed interruption types and developer-wise activity.
- Identified potential Slack-to-coding temporal proximity pairs.
- Generated developer-wise potential interruption summaries.
- Exported Week 3 analysis results as CSV files.

### Current Dataset Summary

| Metric | Records |
|---|---:|
| Raw dataset | 1,515 |
| Duplicate records removed | 15 |
| Cleaned dataset | 1,500 |
| GitHub events | 461 |
| Slack events | 384 |
| IDE events | 655 |
| Total events in ClickHouse | 1,500 |

### Dashboard Analytics
The dashboard currently displays:
- Event distribution by source.
- Developer activity insights.
- Developer activity comparison.
- Highest activity developer.
- Total event count.

### Final Testing Results
- API health check (`/`) – Passed.
- Analytics endpoint (`/analytics`) – Passed.
- Developer activity endpoint (`/developer-activity`) – Passed.
- ClickHouse data verification – Passed.
- CSV record count verification – Passed.
- React dashboard and API connection – Verified.
- GitHub commit and push – Successful.

### Important Analysis Note
Temporal proximity between Slack events and coding events indicates potential interruption relationships. It does not establish confirmed causation, actual productivity loss, or measured cognitive load.

Some session and timestamp fields are incomplete. Further session-level validation is needed before making reliable flow-state measurements.

### Remaining Tasks
- Refine uninterrupted Flow-State detection logic.
- Improve context-switching metrics using reliable session-level event relationships.
- Develop more reliable cognitive load indicators.
- Validate analytics against complete session-level data.
- Enhance dashboard insights and visual presentation.
- Prepare final project documentation and demonstration.

### Project Status
The initial end-to-end analytics pipeline is operational.

The cleaned dataset is loaded into ClickHouse, FastAPI endpoints are working, and the React dashboard successfully displays analytics from the database.
