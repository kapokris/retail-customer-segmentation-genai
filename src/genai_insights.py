import os
import pandas as pd

# Get project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEGMENTS_PATH = os.path.join(PROJECT_ROOT, "data", "customer_segments.csv")
SUMMARY_PATH = os.path.join(PROJECT_ROOT, "data", "segment_summary.csv")
INSIGHTS_PATH = os.path.join(PROJECT_ROOT, "data", "genai_insights.txt")

segments = pd.read_csv(SEGMENTS_PATH)
summary = pd.read_csv(SUMMARY_PATH)

def generate_insights(summary_df):
    insights = []
    for _, row in summary_df.iterrows():
        segment = int(row["Segment"])
        customers = int(row["NumCustomers"])
        avg_sales = round(row["TotalSales"], 2)
        avg_purchases = round(row["NumPurchases"], 1)

        if avg_sales > summary_df["TotalSales"].mean():
            label = "High-Value Customers"
        elif avg_purchases < summary_df["NumPurchases"].mean():
            label = "At-Risk / Low Engagement Customers"
        else:
            label = "Regular Customers"

        insight = (
            f"Segment {segment} ({label}) includes {customers} customers. "
            f"On average, they make {avg_purchases} purchases with "
            f"average spend of ${avg_sales}."
        )
        insights.append(insight)
    return insights

insights = generate_insights(summary)

# Print insights
for i in insights:
    print(i)

# Save insights to a text file
with open(INSIGHTS_PATH, "w") as f:
    for i in insights:
        f.write(i + "\n")
