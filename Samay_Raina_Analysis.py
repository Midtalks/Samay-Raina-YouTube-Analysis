import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = r"C:\Users\PARAS\OneDrive\Documents\Samay_Raina_YouTube_Analysis\Samay_Raina_YouTube_Analysis.xlsx"
excel = pd.ExcelFile(file_path)
print(excel.sheet_names)

# Load raw video data
df = pd.read_excel(file_path, sheet_name="Raw_Data")

# Show dataset size
print("Dataset Shape:", df.shape)

# Show column names
print("\nColumns:")
print(df.columns.tolist())

# Show missing values
print("\nMissing Values:")
print(df.isnull().sum())


# Clean extra spaces from column names
df.columns = df.columns.str.strip()

print("\nCleaned Column Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nBasic Statistics:")
print(df[["Views", "Likes", "Comments", "Duration_Min",
          "Like_Rate_%", "Comment_Rate_%"]].describe().round(2))


print("\nEngagement Rate Check:")

print(df[[
    "Video_Title",
    "Views",
    "Likes",
    "Comments",
    "Like_Rate_%",
    "Comment_Rate_%"
]].to_string(index=False))

print("\nCalculated Rates (percentage):")

df["Calculated_Like_Rate_%"] = (
    df["Likes"] / df["Views"] * 100
)

df["Calculated_Comment_Rate_%"] = (
    df["Comments"] / df["Views"] * 100
)

print(df[[
    "Video_Title",
    "Calculated_Like_Rate_%",
    "Calculated_Comment_Rate_%"
]].round(3).to_string(index=False))


# Calculate engagement rates as percentages
df["Calculated_Like_Rate_%"] = (
    df["Likes"] / df["Views"] * 100
)

df["Calculated_Comment_Rate_%"] = (
    df["Comments"] / df["Views"] * 100
)

# Rank videos by like rate
ranked_videos = df.sort_values(
    by="Calculated_Like_Rate_%",
    ascending=False
)

print("\nVIDEO ENGAGEMENT RANKING")
print("=" * 90)

print(
    ranked_videos[[
        "Video_Title",
        "Views",
        "Calculated_Like_Rate_%",
        "Calculated_Comment_Rate_%"
    ]].round(3).to_string(index=False)
)

# Average rates across all 8 videos
print("\nOVERALL AVERAGES")
print("Average Like Rate:",
      round(df["Calculated_Like_Rate_%"].mean(), 3), "%")

print("Average Comment Rate:",
      round(df["Calculated_Comment_Rate_%"].mean(), 3), "%")


# Chart: Like Rate by Video
chart_df = df.sort_values(
    by="Calculated_Like_Rate_%",
    ascending=True
)

plt.figure(figsize=(12, 7))

plt.barh(
    chart_df["Video_Title"].str.slice(0, 48),
    chart_df["Calculated_Like_Rate_%"]
)

plt.xlabel("Like Rate (%)")
plt.ylabel("Video")
plt.title("Samay Raina: Like Rate by Video")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
   r"C:\Users\PARAS\OneDrive\Documents\Samay_Raina_YouTube_Analysis\Samay_Raina_Like_Rate.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Chart 2: Views vs Like Rate

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Views"] / 1_000_000,
    df["Calculated_Like_Rate_%"],
    s=100
)

plt.xlabel("Views (Millions)")
plt.ylabel("Like Rate (%)")
plt.title("Samay Raina: Views vs Like Rate")
plt.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig(
   r"C:\Users\PARAS\OneDrive\Documents\Samay_Raina_YouTube_Analysis\Samay_Raina_Views_vs_Like_Rate.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Step 7: Automatic Business Insights

highest_views = df.loc[df["Views"].idxmax()]
lowest_views = df.loc[df["Views"].idxmin()]
highest_like_rate = df.loc[
    df["Calculated_Like_Rate_%"].idxmax()
]
lowest_like_rate = df.loc[
    df["Calculated_Like_Rate_%"].idxmin()
]

print("\n" + "=" * 60)
print("SAMAY RAINA YOUTUBE ANALYSIS — KEY FINDINGS")
print("=" * 60)

print(
    f"\nHighest Views: {highest_views['Video_Title']}"
    f"\nViews: {highest_views['Views']:,}"
)

print(
    f"\nLowest Views: {lowest_views['Video_Title']}"
    f"\nViews: {lowest_views['Views']:,}"
)

print(
    f"\nHighest Like Rate: {highest_like_rate['Video_Title']}"
    f"\nLike Rate: {highest_like_rate['Calculated_Like_Rate_%']:.3f}%"
)

print(
    f"\nLowest Like Rate: {lowest_like_rate['Video_Title']}"
    f"\nLike Rate: {lowest_like_rate['Calculated_Like_Rate_%']:.3f}%"
)

print(
    f"\nAverage Views: {df['Views'].mean():,.0f}"
)

print(
    f"Average Like Rate: "
    f"{df['Calculated_Like_Rate_%'].mean():.3f}%"
)

print(
    f"Average Comment Rate: "
    f"{df['Calculated_Comment_Rate_%'].mean():.3f}%"
)

print("\nAnalysis completed successfully.")


# Step 9: Export cleaned analysis report

report = df[[
    "Video_Title",
    "Publish_Date",
    "Views",
    "Likes",
    "Comments",
    "Calculated_Like_Rate_%",
    "Calculated_Comment_Rate_%",
    "Duration_Min"
]].copy()

report["Views_Rank"] = report["Views"].rank(
    ascending=False,
    method="min"
).astype(int)

report["Like_Rate_Rank"] = report[
    "Calculated_Like_Rate_%"
].rank(
    ascending=False,
    method="min"
).astype(int)

report = report.sort_values("Views_Rank")

output_path = (
    r"C:\Users\PARAS\OneDrive\Documents"
    r"\Samay_Raina_YouTube_Analysis"
    r"\Samay_Raina_Analysis_Report.csv"
)

report.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nAnalysis report exported to:")
print(output_path)


# Step 10: Load subscriber history sheets

socialblade = pd.read_excel(
    file_path,
    sheet_name="SocialBlade_Monthly"
)

hypeauditor = pd.read_excel(
    file_path,
    sheet_name="HypeAuditor_History"
)

print("\nSOCIALBLADE DATA")
print("Shape:", socialblade.shape)
print("Columns:", socialblade.columns.tolist())
print(socialblade.head(5).to_string(index=False))

print("\nHYPEAUDITOR DATA")
print("Shape:", hypeauditor.shape)
print("Columns:", hypeauditor.columns.tolist())
print(hypeauditor.head(5).to_string(index=False))


# Step 11: Monthly subscriber change chart

socialblade["Date"] = pd.to_datetime(socialblade["Date"])

socialblade = socialblade.sort_values("Date")

plt.figure(figsize=(12, 6))

plt.plot(
    socialblade["Date"],
    socialblade["Monthly_Subscriber_Change"] / 1000,
    marker="o"
)

plt.axhline(y=0, linestyle="--", alpha=0.7)

plt.xlabel("Month")
plt.ylabel("Monthly Subscriber Change (Thousands)")
plt.title("Samay Raina — Monthly Subscriber Change (SocialBlade)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
    r"C:\Users\PARAS\OneDrive\Documents\Samay_Raina_YouTube_Analysis\Samay_Raina_Subscriber_Growth.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nSubscriber growth chart saved successfully.")


# Step 12: HypeAuditor subscriber count trend

hypeauditor["Date"] = pd.to_datetime(hypeauditor["Date"])
hypeauditor = hypeauditor.sort_values("Date")

plt.figure(figsize=(10, 6))

plt.plot(
    hypeauditor["Date"],
    hypeauditor["Subscriber_Count"] / 1_000_000,
    marker="o"
)

plt.xlabel("Date")
plt.ylabel("Subscribers (Millions)")
plt.title("Samay Raina — Subscriber Count Trend (HypeAuditor)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(
   r"C:\Users\PARAS\OneDrive\Documents\Samay_Raina_YouTube_Analysis\Samay_Raina_HypeAuditor_Trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nHypeAuditor subscriber trend chart saved successfully.")



