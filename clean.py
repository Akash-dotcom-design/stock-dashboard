import pandas as pd

# Load the raw data
df = pd.read_csv("sp500_stocks.csv")

# Convert Date column to proper date format
# WHY: Python reads dates as plain text by default
# We need real dates so our charts can plot them correctly on a timeline
df['Date'] = pd.to_datetime(df['Date'])

# Remove all rows where price data is missing
# WHY: Empty rows = broken charts. We only keep rows that have actual numbers
df = df.dropna(subset=['Close', 'Volume', 'Open', 'High', 'Low'])

# Sort by date oldest to newest
# WHY: Charts flow left to right — oldest data on left, newest on right
df = df.sort_values(['Symbol', 'Date'])

# Save the cleaned data as a new file
# WHY: We never overwrite raw data — always keep the original safe!
df.to_csv("cleaned_stocks.csv", index=False)

print("✅ Data cleaned successfully!")
print("Total rows after cleaning:", len(df))