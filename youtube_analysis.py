import pandas as pd

# Load CSV
df = pd.read_csv('USvideos.csv')

# Drop rows where the video was removed or had errors
df = df[df['video_error_or_removed'] == False]

# Convert trending_date to datetime format
df['trending_date'] = pd.to_datetime(df['trending_date'], format='%y.%d.%m')

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'])

# Reset index
df = df.reset_index(drop=True)

# See first 5 rows
print(df.head())

# Check columns and missing values
print(df.info())

# Check for any remaining missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Drop rows with missing values (just in case)
df = df.dropna()

# Create new columns for analysis
df['publish_date'] = df['publish_time'].dt.date
df['publish_hour'] = df['publish_time'].dt.hour

print("\nCleaned dataset shape:", df.shape)
print(df[["title", "publish_date", "publish_hour"]].head())