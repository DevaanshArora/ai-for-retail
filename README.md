# Retail KPI Monitoring System

## Overview
This project implements a Business Intelligence (BI) tool for retail and e-commerce analytics. It provides automated monitoring of key performance indicators (KPIs), detects revenue anomalies, performs causal analysis, and suggests actionable business strategies.

## Features
- **KPI Monitoring**: Tracks daily revenue and category performance.
- **Anomaly Detection**: Identifies significant deviations in revenue trends.
- **Causal Analysis**: Correlates revenue changes with metrics like Sales, Discounts, and Customer Ratings.
- **Recommendations**: Generates business actions based on identified drivers.
- **Query Interface**: Supports natural language queries for data exploration.

## Components
- `main.py`: CLI entry point.
- `data_loader.py`: Data ingestion.
- `kpi_monitor.py`: Metric aggregation.
- `deviation_detector.py`: Anomaly detection logic.
- `causal_analyzer.py`: Driver analysis.
- `action_recommender.py`: Recommendation engine.
- `agent.py`: NL query handler.

## Installation

1.  **Environment Setup**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Configuration**:
    Create a `.env` file:
    ```
    OPENAI_API_KEY=your_key_here
    ```

3.  **Data**:
    ```bash
    python3 generate_data.py
    ```

## Usage

```bash
# Monitor trends
python3 main.py monitor --days 7

# Check status
python3 main.py status

# Analyze specific date
python3 main.py analyze 2026-01-01 Decline

# Get recommendations
python3 main.py recommend 2026-01-01 Decline

# Ask questions
python3 main.py query "What is the total revenue?"
```

## Streamlit Dashboard
Launch the interactive web interface:
```bash
streamlit run app.py
```
