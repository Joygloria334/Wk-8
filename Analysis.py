# analysis.py
# CORD-19 Data Analysis Assignment
# Parts 1 & 2: Data Loading, Exploration, and Cleaning

import pandas as pd
import numpy as np

# ========================================
# PART 1: DATA LOADING AND BASIC EXPLORATION
# ========================================

print("=== PART 1: DATA LOADING AND BASIC EXPLORATION ===")

# Load the data
print("Loading data...")
df = pd.read_csv(
    'metadata.csv',
    on_bad_lines='skip',    
    engine='python'
)

# Show first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Show shape (rows, columns)
print("\nDataset shape:", df.shape)

# Show data types
print("\nData types:")
print(df.dtypes)

# Check missing values
print("\nMissing values per column:")
missing_values = df.isnull().sum()
print(missing_values)

# Basic stats (for all columns)
print("\nBasic stats:")
print(df.describe(include='all'))

# ========================================
# PART 2: DATA CLEANING AND PREPARATION
# ========================================

print("\n\n=== PART 2: DATA CLEANING AND PREPARATION ===")

# Calculate missing percentages
missing_pct = (missing_values / len(df)) * 100
missing_summary = pd.DataFrame({
    'Missing Count': missing_values,
    'Missing %': missing_pct.round(2)
}).sort_values('Missing %', ascending=False)

print("\nMissing values summary (sorted by % missing):")
print(missing_summary)

# Identify columns with >90% missing values to drop
high_missing_cols = missing_summary[missing_summary['Missing %'] > 90].index.tolist()
print(f"\nColumns with >90% missing values (will be dropped): {high_missing_cols}")

# Create cleaned dataset
df_clean = df.drop(columns=high_missing_cols)
print(f"\nCleaned dataset shape: {df_clean.shape}")

# Convert publish_time to datetime
print("\nConverting publish_time to datetime...")
df_clean['publish_date'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
successful_dates = df_clean['publish_date'].notna().sum()
print(f"Successfully converted {successful_dates} out of {len(df_clean)} dates")

# Extract year for time-based analysis
df_clean['year'] = df_clean['publish_date'].dt.year
print(f"\nYear distribution:")
year_counts = df_clean['year'].value_counts().sort_index()
print(year_counts)

# Create abstract word count (OPTIMIZED for speed)
print("\nCreating abstract word count...")
def count_words(text):
    if pd.isna(text) or text == '':
        return 0
    return len(str(text).split())

df_clean['abstract_word_count'] = df_clean['abstract'].apply(count_words)
print("Abstract word count statistics:")
print(df_clean['abstract_word_count'].describe())

# Save cleaned data for Parts 3 & 4
print("\nSaving cleaned data to 'metadata_clean.csv'...")
df_clean.to_csv('metadata_clean.csv', index=False)
print("Cleaned data saved successfully!")

print("\n=== PARTS 1 & 2 COMPLETED ===")
print("Ready for Part 3: Data Analysis and Visualization")