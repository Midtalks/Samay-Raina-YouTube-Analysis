# Samay Raina YouTube Performance Analysis

## Project Overview

This project analyzes publicly available performance metrics for eight selected videos from Samay Raina's YouTube channel. It explores video views, likes, comments, engagement rates, and third-party subscriber-growth estimates.

The project demonstrates an end-to-end data analysis workflow using Python, SQL, Excel, MySQL, and Power BI. The findings are presented through visualizations, a cleaned analysis report, SQL queries, and an interactive Power BI dashboard.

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

The analysis covers eight selected videos and historical subscriber information collected from third-party sources.

## Key Findings

Based on the eight videos included in the dataset:

- **Total views:** approximately 523.86 million
- **Average views per video:** approximately 65.48 million
- **Highest views:** IGL S2 EP5, approximately 82.84 million
- **Highest like rate:** *Samay Raina - STILL ALIVE (Full Special)*, approximately 5.465%
- **Lowest like rate:** IGL S2 EP5, approximately 1.551%
- **Average like rate:** approximately 2.999%
- **Average comment rate:** approximately 0.121%

These findings describe the selected sample only and should not be interpreted as a complete measure of channel performance.

## Subscriber Growth Analysis

### Social Blade

The Social Blade data contains monthly subscriber-change estimates. The recorded changes from April to September 2026 total approximately 4.53 million subscribers.

These figures are third-party estimates and may differ from official YouTube Analytics data.

### HypeAuditor

The HypeAuditor dataset contains subscriber-count snapshots recorded on selected dates. The analysis examines changes in reported subscriber counts over the available observation period.

HypeAuditor snapshots and Social Blade monthly estimates use different reporting methods and time intervals, so their results should not be treated as directly equivalent.

## Visualizations and Dashboard

The project includes the following visualizations:

- Like rate by video
- Views versus like rate
- Monthly subscriber changes reported by Social Blade
- HypeAuditor subscriber-count trend
- Views by video in Power BI
- KPI cards for total views, average views, and average like rate
- Subscriber-growth charts for Social Blade and HypeAuditor

The Power BI dashboard brings the main video-performance metrics and subscriber trends together in one report.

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
8. Created a Power BI dashboard to communicate the findings.

## Limitations

- The analysis covers only eight selected videos and is not representative of the entire channel.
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
