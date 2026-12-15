
-- 1. Leads by lifecycle stage
SELECT
    lifecycle_stage,
    COUNT(*) AS total_leads
FROM lifecycle_leads
GROUP BY lifecycle_stage
ORDER BY total_leads DESC;


-- 2. Workload per team and priority
SELECT
    assigned_team,
    priority,
    COUNT(*) AS total_leads
FROM lifecycle_leads
GROUP BY assigned_team, priority
ORDER BY assigned_team, priority;


-- 3. Customer lifetime value for customers
-- with contracts ending in the next 90 days
WITH renewal_customers AS (
    SELECT DISTINCT lead_id
    FROM orders
    WHERE DATE(contract_end_date)
        BETWEEN DATE('2026-11-16')
        AND DATE('2027-02-14')
),
customer_values AS (
    SELECT
        lead_id,
        SUM(amount) AS customer_lifetime_value
    FROM orders
    GROUP BY lead_id
)
SELECT
    l.lead_id,
    l.company,
    cv.customer_lifetime_value
FROM renewal_customers rc
JOIN customer_values cv
    ON rc.lead_id = cv.lead_id
JOIN leads l
    ON l.lead_id = rc.lead_id
ORDER BY cv.customer_lifetime_value DESC;


-- 4. Best lead source based on SQL-or-better leads
SELECT
    source,
    COUNT(*) AS total_leads,
    SUM(
        CASE
            WHEN lifecycle_stage IN (
                'Sales Qualified',
                'Opportunity',
                'Customer',
                'At Risk'
            )
            THEN 1 ELSE 0
        END
    ) AS sql_or_better_leads,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN lifecycle_stage IN (
                    'Sales Qualified',
                    'Opportunity',
                    'Customer',
                    'At Risk'
                )
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS sql_or_better_percentage
FROM lifecycle_leads
GROUP BY source
ORDER BY sql_or_better_percentage DESC;


-- 5. High-severity open-ticket customers ranked by value
WITH customer_values AS (
    SELECT
        lead_id,
        SUM(amount) AS customer_value
    FROM orders
    GROUP BY lead_id
),
high_risk_tickets AS (
    SELECT
        lead_id,
        COUNT(*) AS high_severity_open_tickets
    FROM tickets
    WHERE severity = 'High'
      AND status IN ('Open', 'Pending', 'Escalated')
    GROUP BY lead_id
)
SELECT
    l.lead_id,
    l.company,
    cv.customer_value,
    hrt.high_severity_open_tickets
FROM customer_values cv
JOIN high_risk_tickets hrt
    ON cv.lead_id = hrt.lead_id
JOIN leads l
    ON l.lead_id = cv.lead_id
ORDER BY cv.customer_value DESC;
