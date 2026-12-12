# Samay Raina YouTube Performance Analysis

## Project Overview

This project analyzes publicly available performance metrics for ten selected videos from Samay Raina's YouTube channel. It explores video views, likes, comments, engagement rates, and third-party subscriber-growth estimates.

The project demonstrates an end-to-end data analysis workflow using Python, SQL, Excel, MySQL, and Power BI. The findings are presented through visualizations, a cleaned analysis report, SQL queries, and a two-page interactive Power BI dashboard.

## Objectives

- Compare views across selected YouTube videos.
- Calculate and compare like and comment engagement rates.
- Rank videos by views and engagement metrics.
- Analyze monthly subscriber-change estimates reported by Social Blade.
- Examine subscriber-count snapshots reported by HypeAuditor.
- Practice data analysis using Python, Pandas, NumPy, and SQL.
- Build visualizations and an interactive Power BI dashboard.
- Communicate findings clearly while acknowledging data limitations.

## Tools and Technologies

- **Python** — analysis workflow and report generation
- **Pandas** — data manipulation and analysis
- **NumPy** — numerical operations
- **Matplotlib** — chart creation
- **SQL** — analytical queries
- **MySQL** — database and view creation
- **Microsoft Excel** — dataset storage and analysis
- **Microsoft Power BI** — interactive dashboard and data visualization

## Dataset

The Excel workbook contains the following sheets:

- `Raw_Data` — selected video performance metrics
- `Analysis` — calculated metrics and video comparisons
- `Subscriber_History` — historical subscriber records
- `SocialBlade_Monthly` — monthly subscriber-change estimates
- `HypeAuditor_History` — subscriber-count snapshots

The video-performance dashboard covers ten selected videos. Subscriber analysis uses historical information collected from third-party sources.

## Key Findings

Based on the current Power BI dashboard:

- **Total views:** 695 million
- **Total likes:** 19 million
- **Total comments:** 717 thousand
- **Videos analysed:** 10
- **Latest subscribers:** approximately 12.45 million
- **HypeAuditor total subscriber change:** approximately 941 thousand
- **Social Blade subscriber growth:** approximately 6 million

These findings describe the selected dataset and available reporting periods only. Subscriber-growth figures from different providers should not be treated as directly equivalent.

## Subscriber Growth Analysis

### Social Blade

The Social Blade data contains monthly subscriber-change estimates from January 2025 to September 2026.

The Power BI dashboard presents monthly subscriber changes separately to show reported growth and losses over time.

These figures are third-party estimates and may differ from official YouTube Analytics data.

### HypeAuditor

The HypeAuditor dataset contains subscriber-count snapshots recorded on selected dates.

The available records cover September 2026 to December 2026. The analysis examines subscriber-count trends and changes between reported observations.

HypeAuditor snapshots and Social Blade monthly estimates use different reporting methods and time intervals, so their results should not be treated as directly equivalent.

## Visualizations and Dashboard

The Power BI report contains two pages.

### Page 1: YouTube Channel Analytics

- Total Views KPI
- Total Likes KPI
- Total Comments KPI
- Videos Analysed KPI
- Top Videos by Views
- Views Distribution by Video Type
- Likes & Comments Comparison
- Top 5 Most Liked Videos
- Video Performance Data Table
- Video Type Slicer

### Page 2: Subscriber Growth Analysis

- Latest Subscribers (Millions)
- HypeAuditor Total Subscriber Change
- Social Blade Subscriber Growth
- HypeAuditor Subscriber Growth Over Time
- Social Blade Monthly Subscriber Growth
- HypeAuditor Daily Subscriber Change

## Project Files and Outputs

- `Samay_Raina_YouTube_Analysis.xlsx` — Excel workbook containing the dataset and analysis
- `Samay_Raina_Analysis.py` — Python analysis script
- `Samay_Raina_Analysis_Report.csv` — exported analysis report
- `Samay_Raina_SQL_Analysis.sql` — SQL analysis queries
- `Samay_Raina_YouTube_Dashboard.pbix` — Power BI dashboard
- `Samay_Raina_PowerBI_Dashboard.png` — dashboard screenshot
- `Samay_Raina_Like_Rate.png` — like-rate visualization
- `Samay_Raina_Views_vs_Like_Rate.png` — views versus like-rate visualization
- `Samay_Raina_Subscriber_Growth.png` — subscriber-growth visualization
- `Samay_Raina_HypeAuditor_Trend.png` — HypeAuditor trend visualization

## Methodology

1. Collected and organized publicly available video-performance metrics.
2. Loaded the dataset into Python using Pandas.
3. Cleaned column names and prepared fields for analysis.
4. Calculated engagement rates and ranked videos.
5. Generated charts using Matplotlib.
6. Exported the analysis results to CSV.
7. Stored and queried analytical data using MySQL and SQL.
8. Imported the relevant datasets into Power BI.
9. Created DAX measures and KPI cards.
10. Developed a two-page Power BI dashboard to communicate video performance and subscriber trends.

## Limitations

- The analysis covers ten selected videos and is not representative of the entire channel.
- Video views, likes, and comments may change over time.
- Some values are approximate or collected at different times.
- Social Blade and HypeAuditor provide third-party estimates or snapshots, not official YouTube Analytics data.
- Differences between data providers may result from different collection times, definitions, or estimation methods.
- The dataset does not provide a controlled before-and-after comparison that establishes the effect of a specific event.
- Observed patterns and relationships do not establish causation.

## Conclusion

This project demonstrates a practical data-analysis workflow, including data preparation, exploratory analysis, engagement calculations, SQL queries, database views, chart generation, CSV reporting, and Power BI dashboard development.

It provides an opportunity to practice analytical thinking, data visualization, and communicating evidence-based findings while recognizing the limitations of publicly available data.

## Author

Data Analyst Portfolio Project