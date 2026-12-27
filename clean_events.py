import polars as pl

# Read JSON files
github_df = pl.read_json("github_events.json")
slack_df = pl.read_json("slack_events.json")
ide_df = pl.read_json("ide_events.json")

# Standardize GitHub data
github_df = github_df.with_columns(
    pl.lit("GitHub").alias("source"),
    pl.col("repository").alias("target"),
    pl.lit(None, dtype=pl.Int64).alias("duration_minutes")
).drop("repository")

# Standardize Slack data
slack_df = slack_df.with_columns(
    pl.lit("Slack").alias("source"),
    pl.col("channel").alias("target"),
    pl.lit(None, dtype=pl.Int64).alias("duration_minutes")
).drop("channel")

# Standardize IDE data
ide_df = ide_df.with_columns(
    pl.lit("IDE").alias("source"),
    pl.col("application").alias("target")
).drop("application")
# Convert timestamps
github_df = github_df.with_columns(
    pl.col("timestamp").str.to_datetime()
)

slack_df = slack_df.with_columns(
    pl.col("timestamp").str.to_datetime()
)

ide_df = ide_df.with_columns(
    pl.col("timestamp").str.to_datetime()
)

# Combine datasets
combined_df = pl.concat(
    [github_df, slack_df, ide_df],
    how="diagonal"
)

# Sort by timestamp
combined_df = combined_df.sort("timestamp")

# Display results
print("Combined Dataset Shape:", combined_df.shape)
print("Columns:", combined_df.columns)
print(combined_df)
# Export cleaned dataset
combined_df.write_csv("CogniStream_Combined_Events.csv")
print("Cleaned dataset exported successfully!")
