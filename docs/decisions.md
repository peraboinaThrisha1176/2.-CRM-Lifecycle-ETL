
# Project Decisions and Business Assumptions

## 1. Fixed As-of Date

The pipeline uses 2026-11-16 as the fixed as-of date.

This ensures consistent date validation and renewal analysis across repeated runs.

## 2. Email Validation

Email is used as an important contact and matching field.

Records with missing or invalid email addresses are rejected because they cannot be reliably contacted.

Missing phone numbers are allowed because email can still be used for communication.

## 3. Duplicate Handling

Duplicate records are identified using their unique record IDs.

The first occurrence is retained, and subsequent duplicate records are quarantined with a rejection reason.

## 4. Future-Dated Records

Records with dates later than the fixed as-of date are rejected.

This prevents future activities, opportunities, orders, and tickets from affecting current business decisions.

## 5. Lead Scoring

Activity weights are selected based on the level of customer engagement.

Demo requests and meetings receive higher scores because they indicate stronger purchase interest.

Web visits and email opens receive lower scores because they indicate early engagement.

## 6. Lifecycle Rules

Lifecycle stages follow a priority-based decision order.

Customers with high-severity open tickets are classified as At Risk before other customer conditions.

Customers are identified through valid orders.

Recorded opportunities are prioritized over ordinary lead engagement scores.

## 7. Team Assignment

Teams are assigned according to lifecycle stage.

This ensures that sales, customer success, service, marketing, and win-back teams receive relevant leads.

## 8. Priority Assignment

High priority is assigned to sales-qualified leads, opportunities, and at-risk customers.

Medium priority is assigned to customers and engaged leads.

Low priority is assigned to new and lost leads.

## 9. Database Selection

SQLite is selected because it is lightweight, relational, and suitable for this assignment.

It supports SQL analytics without requiring a separate database server.

## 10. Idempotency and History

The pipeline uses a fixed as-of date and deterministic business rules.

For production, each run should be stored with a run ID, rule version, and execution timestamp. Historical outputs should be retained so rule changes do not overwrite previous classifications.
