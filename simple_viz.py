# simple_viz.py
# Minimal visualization that  work quickly

import pandas as pd
import matplotlib.pyplot as plt

# Load data
print("Loading data...")
df = pd.read_csv('metadata_clean.csv')
print(f"Data loaded: {len(df)} rows")

# 1. Publications by year (2019-2024 only)
print("Creating year plot...")
covid_years = df[(df['year'] >= 2019) & (df['year'] <= 2024)]
year_counts = covid_years['year'].value_counts().sort_index()

plt.figure(figsize=(8, 5))
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year (2019-2024)')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.savefig('year_plot.png')
plt.close()  # Close immediately to free memory
print("Year plot saved!")

# 2. Top 5 journals
print("Creating journal plot...")
top5 = df['journal'].value_counts().head(5)
plt.figure(figsize=(8, 5))
plt.bar(range(len(top5)), top5.values)
plt.title('Top 5 Journals')
plt.xlabel('Journal')
plt.ylabel('Papers')
plt.xticks(range(len(top5)), [str(x)[:20] for x in top5.index], rotation=45)
plt.tight_layout()
plt.savefig('journal_plot.png')
plt.close()
print("Journal plot saved!")

# 3. Source distribution
print("Creating source plot...")
sources = df['source_x'].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(sources.values, labels=sources.index, autopct='%1.1f%%')
plt.title('Source Distribution')
plt.savefig('source_plot.png')
plt.close()
print("Source plot saved!")

print("\n✅ ALL PLOTS COMPLETED SUCCESSFULLY!")
print("Files created: year_plot.png, journal_plot.png, source_plot.png")