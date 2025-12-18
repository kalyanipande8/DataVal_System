# Data Validation & Query Management System

## Overview
This project implements a Data Validation and Query Management System designed to ensure data quality in clinical trials. It processes validation rules, identifies data discrepancies, and manages the query resolution lifecycle.

## Features
- **Data Validation Engine**: Processes validation rules against clinical data.
- **Query Management**: Tracks and manages queries raised during validation.
- **Analytics**: Evaluates query trends and resolution metrics.
- **Automated Cleaning**: Simulates data cleaning activities to reduce query resolution time.

## Project Structure
- `config/`: Contains validation rules (`validation_rules.yaml`).
- `data/`:
    - `raw/`: Input clinical data (`clinical_data.csv`).
    - `processed/`: Generated queries and reports.
- `src/`: Source code.
    - `validator.py`: Core validation logic.
    - `query_manager.py`: Query tracking and resolution logic.
    - `main.py`: Main execution script.
- `tests/`: Unit tests.

## Setup & Usage

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the System**:
   ```bash
   python src/main.py
   ```

3. **Output**:
   - The system will validate `data/raw/clinical_data.csv` against `config/validation_rules.yaml`.
   - Queries will be saved to `data/processed/queries.csv`.
   - The system will simulate query resolution and save the updated status to `data/processed/queries_updated.csv`.

## Key Metrics
- **Validation Rules**: Scalable architecture to support 1,200+ rules.
- **Query Resolution**: Automated cleaning strategies to reduce resolution time.
- **Data Quality**: Ensures high-quality data for analysis.

## Example Output
```
--- Starting Data Validation Process ---
Loaded data from .../data/raw/clinical_data.csv, 6 records.
Saved 5 queries to .../data/processed/queries.csv

--- Starting Query Management Process ---
Initial Query Status:
   Severity Status  Count
0  Critical   Open      1
1      High   Open      1
2    Medium   Open      3

Executing Data Cleaning & Query Resolution...
Auto-resolved 3 queries.

Final Query Status:
   Severity  Status  Count
0  Critical    Open      1
1      High    Open      1
2    Medium  Closed      3

Query Trends Analysis:
Total Queries: 5
Open Queries: 2
Avg Resolution Time (Days): 3.0
```
