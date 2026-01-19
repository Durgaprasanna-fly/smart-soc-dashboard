# Smart SOC Analytics Dashboard

## Overview

The Smart SOC Analytics Dashboard is a Python-based Security Operations
Center (SOC) analytics platform that simulates core SIEM capabilities.
It ingests security logs from multiple sources, correlates events, maps
detections to the MITRE ATT&CK framework, assigns risk scores, and
visualizes threats through an interactive dashboard.

This project is designed as a **portfolio-grade SOC / Blue Team
project**, demonstrating real-world security monitoring, detection
engineering, and incident analysis concepts.

------------------------------------------------------------------------

## Key Features

-   Multi-source log ingestion (Windows, Linux, Web)
-   Log normalization and enrichment
-   MITRE ATT&CK technique mapping
-   Risk scoring with asset criticality awareness
-   Event correlation and campaign-style grouping
-   Interactive SOC dashboard built with Streamlit
-   SQLite backend for lightweight storage

------------------------------------------------------------------------

## Technology Stack

-   **Programming Language:** Python 3
-   **Dashboard:** Streamlit, Plotly
-   **Data Processing:** Pandas, NumPy
-   **Storage:** SQLite
-   **Security Framework:** MITRE ATT&CK
-   **IDE:** Visual Studio Code

------------------------------------------------------------------------

## Project Structure

    smart-soc-dashboard/
    │
    ├── analytics/          # Parsing, correlation, enrichment logic
    ├── detection/          # Detection rules, risk scoring, campaigns
    ├── dashboard/          # Streamlit dashboard and charts
    ├── data/               # Raw and processed log data
    ├── mitre/              # MITRE ATT&CK mappings
    ├── storage/            # SQLite database and helpers
    ├── config/             # Configuration files
    ├── main.py             # Pipeline execution entry point
    ├── requirements.txt    # Python dependencies
    └── README.md

------------------------------------------------------------------------

## Data Sources

-   **Windows Logs:** Authentication failures, privilege usage
-   **Linux Logs:** SSH login attempts and sudo activity
-   **Web Logs:** HTTP authentication failures and probing attempts

All data used is synthetic and generated for learning and demonstration
purposes.

------------------------------------------------------------------------

## Pipeline Workflow

1.  Ingest raw logs from multiple sources
2.  Normalize events into a common schema
3.  Enrich events with MITRE ATT&CK techniques
4.  Correlate events based on time and source
5.  Calculate risk scores using severity and confidence
6.  Store alerts in SQLite database
7.  Visualize alerts in an interactive dashboard

------------------------------------------------------------------------

## How to Run the Project

### 1. Clone the Repository

    git clone <repository-url>
    cd smart-soc-dashboard

### 2. Create Virtual Environment

    python -m venv venv
    venv\Scripts\activate

### 3. Install Dependencies

    pip install -r requirements.txt

### 4. Run the Analytics Pipeline

    python main.py

### 5. Launch the Dashboard

    streamlit run dashboard/app.py

------------------------------------------------------------------------

## Dashboard Highlights

-   SOC overview KPIs
-   High-risk alert identification
-   MITRE ATT&CK risk distribution
-   Severity and source-based filtering
-   Analyst-friendly alert table

------------------------------------------------------------------------

## Use Cases

-   SOC Analyst training
-   Detection engineering practice
-   MITRE ATT&CK learning
-   Blue Team portfolio project
-   Academic cybersecurity projects

------------------------------------------------------------------------

## Future Enhancements

-   Machine learning-based anomaly detection
-   SOAR-style automated response actions
-   ElasticSearch backend integration
-   Threat intelligence enrichment
-   MITRE ATT&CK heatmap visualization

------------------------------------------------------------------------

## Disclaimer

This project is for educational and demonstration purposes only. 


