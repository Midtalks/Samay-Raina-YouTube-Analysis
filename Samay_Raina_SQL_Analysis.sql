
-- =====================================================
-- SAMAY RAINA YOUTUBE ANALYSIS
-- Scope: Selected post-controversy videos and subscriber trends
-- Database: samay_raina_analysis
-- =====================================================

USE samay_raina_analysis;


-- 1. OVERALL VIDEO PERFORMANCE SUMMARY

SELECT
    COUNT(*) AS Total_Videos,
    SUM(Views) AS Total_Views,
    ROUND(AVG(Views), 0) AS Average_Views,
    MAX(Views) AS Highest_Views,
    MIN(Views) AS Lowest_Views,
    ROUND(AVG(Like_Rate_Percent), 2) AS Average_Like_Rate,
    ROUND(AVG(Comment_Rate_Percent), 3) AS Average_Comment_Rate
FROM videos;


-- 2. RANK VIDEOS BY VIEWS AND CALCULATE ENGAGEMENT

SELECT
    Video_Title,
    Views,
    RANK() OVER (ORDER BY Views DESC) AS Views_Rank,
    ROUND(Likes * 100.0 / NULLIF(Views, 0), 2)
        AS Like_Rate_Percent,
    ROUND(Comments * 100.0 / NULLIF(Views, 0), 3)
        AS Comment_Rate_Percent
FROM videos
ORDER BY Views DESC;


-- 3. CREATE A REUSABLE VIDEO PERFORMANCE VIEW

CREATE OR REPLACE VIEW video_performance AS
SELECT
    Video_ID,
    Video_Title,
    Video_Type,
    Publish_Date,
    Views,
    Likes,
    Comments,
    Like_Rate_Percent,
    Comment_Rate_Percent,
    CASE
        WHEN Views >= 80000000 THEN '80M+ Views'
        WHEN Views >= 60000000 THEN '60M to 79.9M Views'
        WHEN Views >= 50000000 THEN '50M to 59.9M Views'
        ELSE 'Below 50M Views'
    END AS Performance_Group
FROM videos;


-- 4. CHECK THE VIDEO PERFORMANCE VIEW

SELECT
    Video_Title,
    Views,
    Performance_Group,
    Like_Rate_Percent,
    Comment_Rate_Percent
FROM video_performance
ORDER BY Views DESC;


-- 5. MONTHLY SUBSCRIBER CHANGE
-- Social Blade estimates, April-September 2026

SELECT
    DATE_FORMAT(Record_Date, '%Y-%m') AS Month,
    Subscriber_Change
FROM subscriber_history
WHERE Data_Source = 'Social Blade'
  AND Record_Date >= '2026-04-01'
  AND Record_Date < '2026-10-01'
ORDER BY Record_Date;


-- 6. SUBSCRIBER GROWTH SUMMARY
-- Same six-month period

SELECT
    COUNT(*) AS Months_Analyzed,
    SUM(Subscriber_Change) AS Total_Growth,
    ROUND(AVG(Subscriber_Change), 0)
        AS Average_Monthly_Growth,
    MAX(Subscriber_Change) AS Highest_Monthly_Growth,
    MIN(Subscriber_Change) AS Lowest_Monthly_Growth
FROM subscriber_history
WHERE Data_Source = 'Social Blade'
  AND Record_Date >= '2026-04-01'
  AND Record_Date < '2026-10-01';


-- 7. HYPEAUDITOR SUBSCRIBER HISTORY
-- Separate source; do not mix with Social Blade estimates

SELECT
    Record_Date,
    Subscriber_Count,
    Subscriber_Change
FROM subscriber_history
WHERE Data_Source = 'HypeAuditor'
ORDER BY Record_Date;


-- 8. SUBSCRIBER GROWTH BY DATA SOURCE

SELECT
    Data_Source,
    COUNT(*) AS Records_Analyzed,
    SUM(Subscriber_Change) AS Recorded_Total_Change
FROM subscriber_history
GROUP BY Data_Source
ORDER BY Data_Source;
