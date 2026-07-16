import pandas as pd

# Load dataset
df = pd.read_csv("data/netflix_titles.csv")

print("Original Shape:", df.shape)

# Show first 5 rows
print(df.head())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Not Available")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Remove rows where title is missing
df = df.dropna(subset=["title"])

# Convert date_added column to datetime
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# Save cleaned dataset
df.to_csv("output/cleaned_netflix.csv", index=False)

print("\nCleaning completed successfully!")
print("Cleaned dataset saved in output folder.")