import polars as pl

# Read cleaned dataset
df = pl.read_csv("CogniStream_Combined_Events.csv")

print("Total Records:", df.height)

# Source-wise analysis
print("\nSource-wise Event Count:")
print(df.group_by("source").len().sort("source"))

# Event type analysis
print("\nEvent Type Count:")
print(df.group_by("event_type").len().sort("event_type"))

# IDE duration analysis
ide_df = df.filter(pl.col("source") == "IDE")

print("\nIDE Duration Statistics:")
print(
    ide_df.select(
        pl.col("duration_minutes").mean().alias("Average Duration"),
        pl.col("duration_minutes").max().alias("Maximum Duration"),
        pl.col("duration_minutes").min().alias("Minimum Duration"),
        pl.col("duration_minutes").sum().alias("Total Duration")
    )
)
