
# CRM Lifecycle Design

## 1. Overview

This project implements a CRM Lifecycle ETL pipeline to clean, validate, score, classify, and route customer leads.

The pipeline processes five datasets:
- Leads
- Activities
- Opportunities
- Orders
- Tickets

The fixed as-of date used for this assignment is 2026-11-16.

## 2. Data Cleaning

Each dataset is validated before loading into the warehouse.

### Leads
- Validated email formats.
- Rejected missing and invalid email addresses.
- Preserved records with missing phone numbers.
- Saved rejected records with rejection reasons.

### Activities
- Standardized activity types.
- Validated activity dates.
- Rejected future-dated activities.
- Removed duplicate activity IDs.

### Opportunities
- Standardized opportunity stages.
- Converted currency amounts into numeric values.
- Rejected invalid amounts and future close dates.
- Removed duplicate opportunity IDs.

### Orders
- Converted order amounts into numeric values.
- Validated order and contract dates.
- Rejected future order dates and invalid records.
- Removed duplicate order IDs.

### Tickets
- Standardized ticket status and severity.
- Validated opened dates.
- Rejected future-dated tickets.
- Removed duplicate ticket IDs.

All rejected records are saved separately with rejection reasons.

## 3. Lead Scoring

Lead scores are calculated based on customer engagement activities.

| Activity | Score |
|---|---:|
| Web Visit | 1 |
| Email Open | 2 |
| Form Submit | 5 |
| Call | 4 |
| Meeting | 6 |
| Demo Request | 8 |

Higher scores indicate stronger engagement.

Leads without activities receive a score of zero.

## 4. Lifecycle Classification

Each clean lead is assigned exactly one lifecycle stage.

| Lifecycle Stage | Business Rule |
|---|---|
| At Risk | Customer with an open high-severity ticket |
| Customer | Lead with at least one order |
| Opportunity | Lead with a recorded opportunity |
| Lost | Lead marked Lost or Disqualified |
| Sales Qualified | Lead score is 15 or higher |
| Engaged | Lead score is between 5 and 14 |
| New Lead | Lead score is below 5 |

The rules are applied in the order shown in the implementation, so customer and opportunity conditions take precedence over lead status and score.

## 5. Team Routing

| Lifecycle Stage | Assigned Team |
|---|---|
| At Risk | Service |
| Customer | Customer Success (Onboarding) |
| Opportunity | Enterprise Sales |
| Lost | Win-back |
| Sales Qualified | Inside Sales |
| Engaged | Marketing Nurture |
| New Lead | Marketing Nurture |

## 6. Priority Assignment

- High: At Risk, Opportunity, and Sales Qualified.
- Medium: Customer and Engaged.
- Low: Lost and New Lead.

## 7. Data Warehouse

SQLite is used as the relational data warehouse.

Tables:
- leads
- activities
- opportunities
- orders
- tickets
- lifecycle_leads

The cleaned datasets and lifecycle classifications are loaded into the database.

## 8. Work Queues

Separate CSV work queues are generated for each assigned team.

Leads are sorted by priority and lead score to support follow-up.

## 9. Analytics

Five SQL queries answer business questions about:
1. Leads by lifecycle stage.
2. Workload by team and priority.
3. Customer value for contracts due for renewal.
4. Best lead source based on SQL-or-better leads.
5. High-severity open-ticket customers ranked by value.

## 10. Assumptions

- The fixed as-of date is 2026-11-16.
- Missing or invalid email addresses are rejected.
- Missing phone numbers are allowed.
- Future-dated records are rejected.
- Duplicate records are identified using their respective record IDs.
- A lead with at least one valid order is treated as a customer.
- Lead scores are based on activity weights defined in this document.
- Lifecycle stages and routing rules are deterministic.
