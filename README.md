# CogniStream
## Developer Flow-State & Cognitive Load Analytics

### Project Description
CogniStream is a developer activity analytics project that analyzes coding events, interruptions, and potential cognitive flow patterns using data engineering and analytics tools.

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
- Explored the raw dataset containing 1,515 records.
- Used Polars for data inspection and cleaning.
- Identified and removed 15 duplicate records.
- Handled negative duration values by converting them to null.
- Converted timestamps into datetime format.
- Standardized source and event type labels.
- Identified and flagged 4 suspicious duration records.
- Exported and verified the cleaned dataset containing 1,500 records.

#### Week 2 – Database and Backend Development
- Installed and configured ClickHouse.
- Created the CogniStream database and events table.
- Loaded and verified 6 sample events in the original ClickHouse table.
- Created a new ClickHouse table with nullable timestamp support.
- Loaded and verified all 1,500 cleaned records in the new table.
- Verified source distribution: GitHub – 461, IDE – 655, Slack – 384.
- Developed FastAPI endpoints for analytics and developer activity.
- Configured CORS for frontend-backend communication.

#### Week 2 – Frontend Development
- Built a React dashboard using Tremor components.
- Added GitHub, Slack, IDE, and total event metric cards.
- Added event distribution charts.
- Added developer activity and developer comparison sections.
- Connected the React dashboard to FastAPI endpoints.

#### Week 3 – Flow-State and Interruption Analysis
- Analyzed coding events using Python and Polars.
- Examined developer sessions and coding event sequences.
- Calculated time gaps between coding events.
- Analyzed Slack interruption types and developer-wise activity.
- Identified potential Slack-to-coding temporal proximity pairs.
- Generated developer-wise potential interruption summaries.
- Exported Week 3 analysis results as CSV files.

**Analysis Note:** Temporal proximity indicates potential interruption relationships, not confirmed causation or actual productivity loss. Some session and timestamp data are incomplete.

### Remaining Tasks
- Refine uninterrupted Flow-State detection logic.
- Improve context-switching metrics using reliable session-level event relationships.
- Integrate the full cleaned dataset with FastAPI analytics endpoints.
- Connect the updated analytics to the React dashboard.
- Validate and refine the complete analytics pipeline.
- Polish the final dashboard.
### Latest Progress

- Successfully loaded 1,500 cleaned records into the ClickHouse `events_new` table.
- Verified event counts across GitHub, Slack, and IDE sources.
- Working on connecting the full dataset to the FastAPI backend.
