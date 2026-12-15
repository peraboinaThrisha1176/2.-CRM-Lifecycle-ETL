# CRM Lifecycle ETL Pipeline

## Project Overview

The CRM Lifecycle ETL Pipeline is an end-to-end data engineering project that processes CRM data, removes invalid and duplicate records, calculates lead scores, classifies customer lifecycle stages, and assigns leads to appropriate business teams.

The project uses Python, Pandas, SQLite, and SQL to transform raw CRM data into structured, analytics-ready datasets.

## Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Pytest

## Project Structure

```text
CRM_Lifecycle_ETL_Solution/
│
├── data/
│   └── raw/
│
├── docs/
│   ├── data_dictionary
│   ├── decision.md
│   └── lifecycle_design.md
│
├── output/
│   ├── clean CSV files
│   ├── rejected CSV files
│   ├── crm_warehouse.db
│   ├── lifecycle_leads.csv
│   ├── lead_scores.csv
│   └── analytics_results/
│
├── sql/
│   └── analytics.sql
│
├── src/
│   ├── tests/
│   ├── main.py
│   ├── data_clean.py
│   ├── clean_tickets.py
│   ├── deduplicate_leads.py
│   ├── lead_scoring.py
│   ├── lifecycle.py
│   ├── database.py
│   ├── run_analytics.py
│   ├── team_queues.py
│   └── quarantine_orphans.py
│
└── README.md
```

## ETL Workflow

### 1. Data Cleaning
- Loads raw CRM datasets.
- Removes invalid records.
- Identifies duplicate records.
- Standardizes data formats.
- Separates rejected records for tracking.

### 2. Lead Deduplication
- Normalizes email addresses.
- Identifies duplicate leads.
- Retains primary lead records.
- Maps duplicate lead IDs to primary lead IDs.

### 3. Lead Scoring
- Assigns scores based on customer activities.
- Calculates total scores for each lead.
- Identifies high-engagement leads.

### 4. Lifecycle Classification
Classifies leads into the following stages:

- New Lead
- Engaged
- Sales Qualified
- Opportunity
- Customer
- At Risk
- Lost

### 5. Team Assignment

Routes leads to appropriate teams:

- Inside Sales
- Enterprise Sales
- Marketing Nurture
- Customer Success (Onboarding)
- Service
- Win-back

### 6. Database Loading
Loads cleaned CRM datasets into an SQLite database named `crm_warehouse.db`.

### 7. SQL Analytics
Executes SQL queries to analyze:

- Leads by lifecycle stage.
- Team workload and priority.
- Customer lifetime value.
- Lead source conversion performance.
- High-value customers with high-severity open tickets.

## How to Run the Project

### Install Dependencies

```bash
pip install pandas pytest
```

### Run the ETL Pipeline

From the project root directory:

```bash
python -m src.main
```

### Run SQL Analytics

```bash
python -m src.run_analytics
```

### Run Unit Tests

```bash
python -m pytest src/tests -v
```

