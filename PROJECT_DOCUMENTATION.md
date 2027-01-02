# CogniStream – Project Documentation

## 1. Project Introduction

CogniStream stands for Developer Flow-State and Cognitive Load Analytics.

It is a developer activity analytics project designed to explore coding activities, interruptions, context switching, and potential cognitive flow patterns.

The project uses data engineering, data processing, database management, backend development, and frontend visualization technologies.

## 2. Problem Statement

Software developers frequently work with multiple tools and communication platforms such as GitHub, Slack, and IDEs.

Frequent interruptions and context switching may affect concentration and development workflows.

CogniStream analyzes developer activity events to identify activity patterns and potential interruption relationships.

## 3. Project Objectives

- Collect developer activity events from multiple sources.
- Organize events into structured datasets.
- Clean and transform raw data.
- Store cleaned records in ClickHouse.
- Analyze developer activity and interruption patterns.
- Develop API endpoints to provide analytics.
- Visualize analytics through an interactive dashboard.
- Explore potential flow-state and context-switching indicators.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and backend development |
| Polars | Data cleaning and analysis |
| Apache Airflow | Workflow orchestration |
| ClickHouse | Analytical database |
| FastAPI | Backend API development |
| React | Frontend development |
| Tailwind CSS | Dashboard styling |
| Tremor | Data visualization |
| Git and GitHub | Version control and project hosting |

## 5. System Architecture

The project follows an end-to-end data analytics workflow.

1. Data collection from GitHub, Slack, and IDE event sources.
2. Storage of extracted events in JSON files.
3. Data cleaning and transformation using Polars.
4. Storage of cleaned records in ClickHouse.
5. Data access through FastAPI endpoints.
6. Visualization of analytics using React and Tremor.

Apache Airflow is used to orchestrate the extraction workflow.

## 6. Data Collection

Three Python scripts were developed:

- `github_api.py`
- `slack_api.py`
- `ide_api.py`

These scripts generate event data using mock data.

The extracted events are stored in JSON files:

- `github_events.json`
- `slack_events.json`
- `ide_events.json`

An Apache Airflow DAG named `cognistream_daily_extraction` was configured with three extraction tasks.

## 7. Data Cleaning Using Polars

The raw dataset initially contained 1,515 records.

Polars was used for data inspection, cleaning, and transformation.

Cleaning activities included:

- Identifying and removing duplicate records.
- Handling negative duration values by converting them to null.
- Converting timestamps into datetime format.
- Standardizing source and event type labels.
- Identifying suspicious duration records.
- Exporting the cleaned dataset.

### Cleaning Results

| Description | Count |
|---|---:|
| Raw records | 1,515 |
| Duplicate records removed | 15 |
| Cleaned records | 1,500 |
| Suspicious duration records flagged | 4 |

The cleaned dataset is stored in:

`CogniStream_Cleaned_Dataset.csv`

## 8. ClickHouse Database

ClickHouse was installed and configured as the analytical database.

Database name:

`cognistream`

The cleaned dataset was loaded into the `events_new` table.

### Verified Event Distribution

| Source | Events |
|---|---:|
| GitHub | 461 |
| Slack | 384 |
| IDE | 655 |
| Total | 1,500 |

The database record count was verified successfully.

## 9. FastAPI Backend

FastAPI was used to create backend services that retrieve analytics from ClickHouse.

The backend implementation is available in:

`main.py`

### API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | API health check |
| `/analytics` | Returns event counts by source |
| `/developer-activity` | Returns developer-wise event counts |

Environment variables are used for database configuration.

CORS is configured to allow communication between the React frontend and FastAPI backend.

## 10. React Dashboard

The frontend dashboard was developed using React, Tailwind CSS, and Tremor.

The dashboard includes:

- GitHub Events metric card.
- Slack Events metric card.
- IDE Events metric card.
- Total Events metric card.
- Event Distribution chart.
- Developer Activity Insights chart.
- Developer Comparison section.
- Highest Activity section.
- Project Status section.

The dashboard retrieves analytics from the FastAPI backend.

## 11. Week 3 – Developer Activity Analysis

Python and Polars were used to explore developer activity patterns.

Analysis activities included:

- Examining coding events and developer sessions.
- Calculating time gaps between coding events.
- Analyzing interruption types.
- Examining Slack activity by developer.
- Identifying potential Slack-to-coding temporal proximity pairs.
- Generating developer-wise potential interruption summaries.

### Analysis Output Files

- `CogniStream_Week3_Developer_Summary.csv`
- `CogniStream_Week3_Interruption_Types.csv`
- `CogniStream_Week3_Potential_Interruptions.csv`

### Important Limitation

Temporal proximity between Slack events and coding events indicates a potential relationship only.

It does not prove that a Slack event caused an interruption or productivity loss.

Incomplete session and timestamp information also limits reliable flow-state measurement.

## 12. Final Testing

The following checks were performed:

| Test | Result |
|---|---|
| FastAPI health check | Passed |
| Analytics API | Passed |
| Developer Activity API | Passed |
| ClickHouse record verification | Passed |
| Cleaned CSV record verification | Passed |
| React dashboard connection | Verified |
| Event Distribution visualization | Verified |
| Developer Activity visualization | Verified |
| GitHub push | Successful |

### Data Verification

The cleaned CSV contains 1,501 lines, including one header row.

Therefore, the actual data record count is 1,500, matching the ClickHouse record count.

## 13. Remaining Improvements

- Refine uninterrupted flow-state detection logic.
- Improve session-level context-switching metrics.
- Develop reliable cognitive load indicators.
- Improve the accuracy of interruption analysis.
- Enhance dashboard analytics and visualizations.
- Validate results using more complete event and session data.

## 14. Conclusion

CogniStream demonstrates an end-to-end developer activity analytics pipeline.

The project combines Python, Polars, Apache Airflow, ClickHouse, FastAPI, and React to collect, process, store, analyze, and visualize developer activity data.

The current implementation successfully displays analytics from 1,500 cleaned records through a connected dashboard.

Further improvements are planned to develop more reliable flow-state and cognitive load indicators.

---

**Project:** CogniStream – Developer Flow-State & Cognitive Load Analytics

**Status:** Initial end-to-end analytics pipeline operational.
