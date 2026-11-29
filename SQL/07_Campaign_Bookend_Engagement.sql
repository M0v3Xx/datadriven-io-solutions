/*
--------------------------------------------------------------------------------
Task: Campaign Bookend Engagement (Asked in: General Assembly)
Platform: DataDriven.io
Difficulty: Hard
Concepts: CTE (WITH), CAST, COUNT, Window Functions (MIN/MAX OVER), CASE WHEN, SUM, GROUP BY, ORDER BY

Business Logic / Problem Statement:
Each row of ad_impressions is one impression stamped to the second, and every
campaign's traffic runs from a first calendar day to a last one. Alphabetically
by campaign, what percentage of each campaign's impressions fell on that first
day and what percentage on that last day, with the fraction kept rather than
cut to a whole number?

Table Schema (ad_impressions):
- impression_id
- user_id
- ad_campaign
- impression_time
- clicked
- revenue
--------------------------------------------------------------------------------
*/

-- Aggregating daily impressions, identifying campaign start/end dates, and calculating first/last day impression percentages
WITH helper1 AS (
    SELECT
        ad_campaign,
        CAST(impression_time AS DATE) AS impression_date,
        COUNT(*) AS daily_impression
    FROM
        ad_impressions
    GROUP BY
        ad_campaign,
        CAST(impression_time AS DATE)),
helper2 AS (
    SELECT
        ad_campaign,
        daily_impression,
        impression_date,
        MIN(impression_date) OVER (PARTITION BY ad_campaign) AS comp_start,
        MAX(impression_date) OVER (PARTITION BY ad_campaign) AS comp_end
    FROM helper1)
SELECT
    ad_campaign,
    100 * CAST(SUM(CASE WHEN impression_date = comp_start THEN daily_impression ELSE 0 END) AS FLOAT) / SUM(daily_impression) AS first_day_pct,
    100 * CAST(SUM(CASE WHEN impression_date = comp_end THEN daily_impression ELSE 0 END) AS FLOAT) / SUM(daily_impression) AS last_day_pct
FROM helper2
GROUP BY ad_campaign
ORDER BY ad_campaign
