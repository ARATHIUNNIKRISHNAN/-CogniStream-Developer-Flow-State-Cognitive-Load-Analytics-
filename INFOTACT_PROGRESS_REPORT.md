# Infotact Internship – Project Progress Report

## Project Details

**Project Name:** CogniStream – Developer Flow-State & Cognitive Load Analytics

**Domain:** Data Analytics

**Project Type:** Data Engineering, Analytics and Dashboard Development

## 1. Project Overview

CogniStream is a developer activity analytics project designed to collect and analyze activity events from different development platforms such as GitHub, Slack and IDE tools.

The main objective is to study developer activity patterns, interruptions and potential context-switching situations through data analysis and visualization.

## 2. Objectives

- Collect developer activity events from multiple sources.
- Clean and transform raw datasets.
- Store structured event data in ClickHouse.
- Build API endpoints to retrieve analytics.
- Develop an interactive dashboard.
- Analyze interruption patterns and developer activity.

## 3. Work Completed

### Week 1 – Project Setup and Data Understanding
- Set up the CogniStream project workspace.
- Reviewed the project requirements and objectives.
- Explored the raw developer activity dataset.
- Identified the main event sources and dataset fields.

### Week 2 – Data Cleaning and Backend Development
- Used Python and Polars for data cleaning and transformation.
- Removed duplicate records.
- Handled missing and suspicious values.
- Prepared a cleaned dataset containing 1,500 records.
- Configured ClickHouse database and loaded the cleaned events.
- Developed FastAPI endpoints for analytics and developer activity.

### Week 3 – Data Analysis and Dashboard
- Analyzed developer activity using Polars.
- Examined interruption types and potential interruptions.
- Generated developer summary and interruption analysis CSV files.
- Developed a React dashboard using charts and metric cards.
- Connected the dashboard with the FastAPI backend.
- Tested the API responses and dashboard data.

## 4. Dataset Summary

The cleaned dataset contains 1,500 records.

| Event Source | Number of Events |
|---|---:|
| GitHub | 461 |
| Slack | 384 |
| IDE | 655 |
| **Total** | **1,500** |

## 5. Dashboard and API Results

The dashboard displays:
- GitHub, Slack and IDE event counts.
- Total event count.
- Event distribution chart.
- Developer activity insights.
- Developer comparison.
- Highest activity developer.

The highest recorded activity in the current dataset is for DEV008, with 163 events.

The following API endpoints were tested successfully:

- `/` – API status
- `/analytics` – Event source counts and total events
- `/developer-activity` – Developer activity summary

## 6. Tools and Technologies Used

- Python
- Polars
- Pandas
- ClickHouse
- FastAPI
- React
- JavaScript
- Recharts
- Apache Airflow
- Git and GitHub
- Jupyter Notebook

## 7. Testing and Validation

- Verified the cleaned dataset contains 1,500 records.
- Verified ClickHouse event counts.
- Tested FastAPI endpoints.
- Confirmed dashboard data is retrieved from the backend.
- Checked project documentation and Git changes.
- Pushed project updates to GitHub.

## 8. Current Limitations

- Activity patterns and nearby events can indicate possible interruptions, but they do not prove that an interruption caused productivity loss.
- More complete session-level data is needed for reliable flow-state analysis.
- Cognitive load cannot yet be measured directly from the available event data.

## 9. Next Steps

- Improve session-level activity analysis.
- Develop more reliable context-switching metrics.
- Explore additional indicators for developer focus and cognitive load.
- Improve the dashboard with further analytical insights.
- Validate findings using more complete activity data.

## 10. Progress Summary

The CogniStream project has progressed from dataset understanding and cleaning to database integration, API development, analytics and dashboard visualization.

A working end-to-end prototype has been developed and tested using 1,500 cleaned developer activity records.

The project is currently at the stage of improving analytical depth and validating developer flow-state and cognitive-load indicators.

---

**Prepared for:** Infotact Solutions Internship Progress Tracking

**Project:** CogniStream
