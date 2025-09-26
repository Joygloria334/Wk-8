# Part 3: Data Analysis and Visualization 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from collections import Counter

# Load cleaned data
print("Loading cleaned data...")
df = pd.read_csv('metadata_clean.csv')
print(f"Loaded {len(df)} rows")

# Set up plotting style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# 1. PUBLICATIONS OVER TIME (FIXED - only show 2019-2024)
print("\nCreating publications over time plot...")
# Only include years 2019-2024 for COVID-19 relevance
covid_df = df[(df['year'] >= 2019) & (df['year'] <= 2024)]
year_counts = covid_df['year'].value_counts().sort_index()
plt.figure(figsize=(10, 6))
plt.bar(year_counts.index, year_counts.values, color='steelblue', alpha=0.8)
plt.title('COVID-19 Research Publications Over Time', fontsize=16, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Number of Papers', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(year_counts.index)
plt.tight_layout()
plt.savefig('publications_over_time.png', dpi=300, bbox_inches='tight')
plt.show()

# 2. TOP JOURNALS (LIMIT TO TOP 10 )
print("\nCreating top journals plot...")
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(10, 6))
plt.barh(range(len(top_journals)), top_journals.values, color='coral')
plt.yticks(range(len(top_journals)), top_journals.index)
plt.title('Top 10 Journals Publishing COVID-19 Research', fontsize=16, fontweight='bold')
plt.xlabel('Number of Papers', fontsize=12)
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('top_journals.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. WORD CLOUD (USE SMALL SAMPLE)
print("\nCreating word cloud of titles...")
# Use only 5000 titles 
sample_size = min(5000, df['title'].notna().sum())
if sample_size > 0:
    sample_titles = df['title'].dropna().sample(n=sample_size, random_state=42)
    all_titles = ' '.join(sample_titles.astype(str))
    words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
    stop_words = {'the', 'and', 'for', 'with', 'this', 'that', 'from', 'which', 'were', 'have', 
                  'been', 'also', 'can', 'has', 'had', 'but', 'not', 'are', 'was', 'will', 'one', 
                  'two', 'covid', 'coronavirus', 'virus', 'disease', 'study', 'research', 'paper', 
                  'results', 'method', 'analysis', 'using', 'based', 'data', 'model', 'patients'}
    filtered_words = [word for word in words if word not in stop_words]
    word_freq = Counter(filtered_words)
    top_words = dict(word_freq.most_common(50))  # Only top 50 words
    
    if top_words:
        wordcloud = WordCloud(width=800, height=400, background_color='white', 
                             max_words=50, colormap='viridis').generate_from_frequencies(top_words)
        plt.figure(figsize=(12, 6))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title('Most Frequent Words in Paper Titles', fontsize=18, fontweight='bold')
        plt.tight_layout()
        plt.savefig('title_wordcloud.png', dpi=300, bbox_inches='tight')
        plt.show()
    else:
        print("No words found for word cloud")
else:
    print("No titles available for word cloud")

# 4. SOURCE DISTRIBUTION
print("\nCreating source distribution plot...")
source_counts = df['source_x'].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Distribution of Papers by Source', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('source_distribution.png', dpi=300, bbox_inches='tight')
plt.show()

print("\n=== ALL VISUALIZATIONS COMPLETED ===")
print("Files saved: publications_over_time.png, top_journals.png, title_wordcloud.png, source_distribution.png")