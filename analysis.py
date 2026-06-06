
import pandas as pd

df = pd.read_csv("web_traffic_sample.csv")

print("Total Visits:", len(df))
print("Most Viewed Page:")
print(df["page"].value_counts().head())

print("\nAverage Session Duration:")
print(df["session_duration_sec"].mean())

print("\nBounce Rate (%):")
print(df["bounce"].mean()*100)
